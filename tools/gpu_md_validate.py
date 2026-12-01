"""GPU Molecular Dynamics (OpenMM 310 K, flexible pocket) validation for top Vina candidates."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import math
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import openmm
import openmm.app as app
import openmm.unit as unit
from pdbfixer import PDBFixer
from rdkit import Chem
from rdkit.Chem import AllChem

ROOT_DIR = Path(__file__).resolve().parent.parent
TARGETS_DIR = ROOT_DIR / "targets"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
DOCS_POSES_DIR = ROOT_DIR / "docs" / "poses"
STATE_DIR = ROOT_DIR / "state"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"

_PDBQT_ELEM_MAP = {
    "A": "C",
    "C": "C",
    "OA": "O",
    "OS": "O",
    "O": "O",
    "NA": "N",
    "NS": "N",
    "N": "N",
    "SA": "S",
    "S": "S",
    "HD": "H",
    "H": "H",
    "F": "F",
    "CL": "Cl",
    "Cl": "Cl",
    "BR": "Br",
    "Br": "Br",
    "I": "I",
    "P": "P",
}

# Bondi radii (nm) & OBC2 scaling factors
_BONDI_RADIUS_NM = {
    "H": 0.120,
    "C": 0.170,
    "N": 0.155,
    "O": 0.150,
    "F": 0.150,
    "P": 0.185,
    "S": 0.180,
    "Cl": 0.175,
    "Br": 0.185,
    "I": 0.198,
}
_OBC_SCALE = {
    "H": 0.85,
    "C": 0.72,
    "N": 0.79,
    "O": 0.85,
    "F": 0.88,
    "P": 0.86,
    "S": 0.96,
    "Cl": 0.80,
    "Br": 0.80,
    "I": 0.80,
}


def _pdbqt_to_rdkit_3d(smiles: str, pose_pdbqt: str) -> Chem.Mol:
    """Map RDKit SMILES bond orders onto the docked heavy-atom PDBQT coordinates and add 3D Hs."""
    pdb_lines = []
    ser = 0
    for ln in pose_pdbqt.splitlines():
        if ln.startswith("ENDMDL"):
            break
        if ln.startswith(("ATOM  ", "HETATM")):
            atype = ln[76:79].strip()
            el = _PDBQT_ELEM_MAP.get(atype, _PDBQT_ELEM_MAP.get(atype.upper(), atype[:1].upper()))
            if el == "H":
                continue
            ser += 1
            pdb_lines.append(
                f"HETATM{ser:5d} {el:>2s}{ser:<2d} UNL A   1    {ln[30:54]}  1.00  0.00          {el:>2s}"
            )
    if not pdb_lines:
        raise ValueError("No heavy atoms found in pose PDBQT")
    pdb_block = "\n".join(pdb_lines) + "\nEND\n"
    pmol = Chem.MolFromPDBBlock(pdb_block, sanitize=False, removeHs=True)
    if pmol is None:
        raise ValueError("Failed to parse PDBQT heavy atoms into RDKit")
    tmpl = Chem.MolFromSmiles(smiles)
    if tmpl is None:
        raise ValueError("Invalid candidate SMILES")
    assigned = AllChem.AssignBondOrdersFromTemplate(tmpl, pmol)
    Chem.SanitizeMol(assigned)
    mol_h = Chem.AddHs(assigned, addCoords=True)
    return mol_h


def _append_mmff94_ligand(
    system: openmm.System,
    mol_h: Chem.Mol,
    lig_xyz_nm: np.ndarray,
    constrain_hbonds: bool = True,
) -> list[int]:
    """Parameterize RDKit ligand with MMFF94 + OBC2 and append to OpenMM System."""
    mp = AllChem.MMFFGetMoleculeProperties(mol_h, mmffVariant="MMFF94")
    if mp is None:
        raise RuntimeError("MMFF94 parameterization failed for ligand")

    forces_by_type = {type(f): f for f in system.getForces()}
    bond_force = forces_by_type[openmm.HarmonicBondForce]
    angle_force = forces_by_type[openmm.HarmonicAngleForce]
    torsion_force = forces_by_type[openmm.PeriodicTorsionForce]
    nb_force = forces_by_type[openmm.NonbondedForce]
    gb_force = forces_by_type.get(openmm.CustomGBForce)

    n_lig = mol_h.GetNumAtoms()
    lig_indices: list[int] = []
    charges: list[float] = []
    sigmas: list[float] = []
    epsilons: list[float] = []

    inv_two_one_sixth = 1.0 / (2.0 ** (1.0 / 6.0))
    for i in range(n_lig):
        atom = mol_h.GetAtomWithIdx(i)
        sym = atom.GetSymbol()
        mass = float(atom.GetMass())
        p_idx = system.addParticle(mass)
        lig_indices.append(p_idx)

        q = float(mp.GetMMFFPartialCharge(i))
        vdw = mp.GetMMFFVdWParams(i, i)
        if vdw is not None and vdw[2] > 0:
            sigma_nm = (float(vdw[2]) * 0.1) * inv_two_one_sixth
            eps_kj = float(vdw[3]) * 4.184
        else:
            sigma_nm = 0.12
            eps_kj = 0.0
        charges.append(q)
        sigmas.append(sigma_nm)
        epsilons.append(eps_kj)

        nb_force.addParticle(q, sigma_nm, eps_kj)
        if gb_force is not None:
            r_nm = _BONDI_RADIUS_NM.get(sym, 0.17)
            offset_r = max(0.05, r_nm - 0.009)
            scale = _OBC_SCALE.get(sym, 0.80)
            gb_force.addParticle([q, offset_r, offset_r * scale])

    # Build adjacency for bonds, angles, torsions, and 1-2/1-3/1-4 exclusions
    adj: list[list[int]] = [[] for _ in range(n_lig)]
    for b in mol_h.GetBonds():
        u, v = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        adj[u].append(v)
        adj[v].append(u)
        bp = mp.GetMMFFBondStretchParams(mol_h, u, v)
        if bp is not None:
            kb_openmm = float(bp[1]) * 60221.4  # mdyne/A -> kJ/(mol*nm^2)
            r0_nm = float(bp[2]) * 0.1
            is_hbond = (
                mol_h.GetAtomWithIdx(u).GetSymbol() == "H"
                or mol_h.GetAtomWithIdx(v).GetSymbol() == "H"
            )
            if constrain_hbonds and is_hbond:
                system.addConstraint(lig_indices[u], lig_indices[v], r0_nm)
            else:
                bond_force.addBond(lig_indices[u], lig_indices[v], r0_nm, kb_openmm)

    for j in range(n_lig):
        nbrs = adj[j]
        for a_idx in range(len(nbrs)):
            for c_idx in range(a_idx + 1, len(nbrs)):
                i, k = nbrs[a_idx], nbrs[c_idx]
                ap = mp.GetMMFFAngleBendParams(mol_h, i, j, k)
                if ap is not None:
                    ka_openmm = float(ap[1]) * 602.214  # mdyne*A/rad^2 -> kJ/(mol*rad^2)
                    th0_rad = math.radians(float(ap[2]))
                    angle_force.addAngle(lig_indices[i], lig_indices[j], lig_indices[k], th0_rad, ka_openmm)

    seen_torsions: set[tuple[int, int, int, int]] = set()
    for b in mol_h.GetBonds():
        j, k = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        for i in adj[j]:
            if i == k:
                continue
            for l in adj[k]:
                if l == j or l == i:
                    continue
                key = (i, j, k, l) if i < l else (l, k, j, i)
                if key in seen_torsions:
                    continue
                seen_torsions.add(key)
                tp = mp.GetMMFFTorsionParams(mol_h, i, j, k, l)
                if tp is not None:
                    _, v1, v2, v3 = tp
                    if abs(v1) > 1e-8:
                        torsion_force.addTorsion(
                            lig_indices[i], lig_indices[j], lig_indices[k], lig_indices[l],
                            1, 0.0, 0.5 * float(v1) * 4.184,
                        )
                    if abs(v2) > 1e-8:
                        torsion_force.addTorsion(
                            lig_indices[i], lig_indices[j], lig_indices[k], lig_indices[l],
                            2, math.pi, 0.5 * float(v2) * 4.184,
                        )
                    if abs(v3) > 1e-8:
                        torsion_force.addTorsion(
                            lig_indices[i], lig_indices[j], lig_indices[k], lig_indices[l],
                            3, 0.0, 0.5 * float(v3) * 4.184,
                        )

    # Ligand internal nonbonded exceptions: 1-2 & 1-3 zeroed; 1-4 scaled (0.833333 elec, 0.50 LJ)
    for src in range(n_lig):
        dist = {src: 0}
        dq = deque([src])
        while dq:
            cur = dq.popleft()
            if dist[cur] >= 3:
                continue
            for nxt in adj[cur]:
                if nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    dq.append(nxt)
        for dst, d in dist.items():
            if dst <= src:
                continue
            p1, p2 = lig_indices[src], lig_indices[dst]
            if d in (1, 2):
                nb_force.addException(p1, p2, 0.0, 1.0, 0.0, replace=True)
            elif d == 3:
                qq = charges[src] * charges[dst] * 0.8333333
                sig = 0.5 * (sigmas[src] + sigmas[dst])
                eps = math.sqrt(max(0.0, epsilons[src] * epsilons[dst])) * 0.5
                nb_force.addException(p1, p2, qq, sig, eps, replace=True)

    return lig_indices


def _kabsch_align(mobile: np.ndarray, ref: np.ndarray, apply_pts: np.ndarray) -> np.ndarray:
    """Superpose `mobile` onto `ref` and transform `apply_pts`."""
    c_mob = mobile.mean(axis=0)
    c_ref = ref.mean(axis=0)
    m0 = mobile - c_mob
    r0 = ref - c_ref
    h = m0.T @ r0
    u, _, vt = np.linalg.svd(h)
    d = np.linalg.det(vt.T @ u.T)
    corr = np.diag([1.0, 1.0, -1.0 if d < 0 else 1.0])
    rot = vt.T @ corr @ u.T
    return (apply_pts - c_mob) @ rot.T + c_ref


def _select_platform(preferred: str = "auto") -> tuple[openmm.Platform, dict[str, str]]:
    """Choose the fastest available OpenMM platform (CUDA -> OpenCL -> CPU)."""
    names = [openmm.Platform.getPlatform(i).getName() for i in range(openmm.Platform.getNumPlatforms())]
    if preferred != "auto":
        if preferred not in names:
            raise RuntimeError(f"Requested OpenMM platform {preferred!r} not available ({names})")
        plat = openmm.Platform.getPlatformByName(preferred)
        props = {"Precision": "mixed"} if preferred in ("CUDA", "OpenCL") else {}
        return plat, props
    for cand in ("CUDA", "OpenCL", "CPU", "Reference"):
        if cand in names:
            plat = openmm.Platform.getPlatformByName(cand)
            props = {"Precision": "mixed"} if cand in ("CUDA", "OpenCL") else {}
            return plat, props
    raise RuntimeError("No OpenMM platform found")


def validate_candidate_md(
    target_id: str,
    mol_id: str,
    smiles: str = "",
    name: str = "",
    pose_pdbqt: str = "",
    ps: float = 50.0,
    temp_k: float = 310.0,
    platform_pref: str = "auto",
    replicates: int = 1,
) -> dict:
    """Run flexible-pocket 310 K Molecular Dynamics on GPU/CPU and return stability metrics."""
    t0 = time.time()
    t_dir = TARGETS_DIR / target_id
    meta = json.loads((t_dir / "target.json").read_text(encoding="utf-8"))

    # Resolve SMILES & docked PDBQT if not passed directly
    sub_id = f"{target_id}_{mol_id}"
    sub_file = SUBMISSIONS_DIR / f"{sub_id}.json"
    if sub_file.exists():
        sub_data = json.loads(sub_file.read_text(encoding="utf-8"))
        smiles = smiles or sub_data.get("smiles", "")
        name = name or sub_data.get("name", mol_id)
        pose_pdbqt = pose_pdbqt or sub_data.get("pose_pdbqt", "")
    if not pose_pdbqt:
        p_file = DOCS_POSES_DIR / f"{sub_id}.pdbqt"
        if p_file.exists():
            pose_pdbqt = p_file.read_text(encoding="utf-8", errors="replace")
    if not smiles or not pose_pdbqt:
        raise FileNotFoundError(f"Missing SMILES or docked PDBQT pose for {sub_id}")

    # Pick closest receptor conformation to the docked ligand coordinates
    mol_h = _pdbqt_to_rdkit_3d(smiles, pose_pdbqt)
    conf = mol_h.GetConformer()
    lig_xyz_A = np.array([list(conf.GetAtomPosition(i)) for i in range(mol_h.GetNumAtoms())], dtype=float)
    lig_center_A = lig_xyz_A.mean(axis=0)
    confs = meta.get("conformations") or []
    if not confs:
        raise RuntimeError(f"No conformations configured for {target_id}")
    best_conf = confs[0]
    best_d2 = float("inf")
    for cand_conf in confs:
        box = cand_conf.get("box") or {}
        if not box:
            continue
        dx = float(lig_center_A[0]) - float(box["center_x"])
        dy = float(lig_center_A[1]) - float(box["center_y"])
        dz = float(lig_center_A[2]) - float(box["center_z"])
        d2 = dx * dx + dy * dy + dz * dz
        if d2 < best_d2:
            best_d2 = d2
            best_conf = cand_conf
    rec_pdb = ROOT_DIR / best_conf["receptor_pdb"]

    # 1. Prepare protein receptor with Amber14 + OBC2 implicit solvent
    fixer = PDBFixer(filename=str(rec_pdb))
    fixer.removeHeterogens(keepWater=False)
    fixer.findMissingResidues()
    fixer.findNonstandardResidues()
    fixer.replaceNonstandardResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.4)

    forcefield = app.ForceField("amber14-all.xml", "implicit/obc2.xml")
    system = forcefield.createSystem(
        fixer.topology,
        nonbondedMethod=app.CutoffNonPeriodic,
        nonbondedCutoff=1.2 * unit.nanometer,
        constraints=app.HBonds,
    )

    # 2. Align & append MMFF94 ligand
    lig_xyz_nm = lig_xyz_A * 0.1
    lig_heavy_local = [i for i in range(mol_h.GetNumAtoms()) if mol_h.GetAtomWithIdx(i).GetSymbol() != "H"]

    lig_indices = _append_mmff94_ligand(system, mol_h, lig_xyz_nm)
    lig_heavy_sys = [lig_indices[i] for i in lig_heavy_local]

    # Combine positions (in nm)
    rec_pos_nm = np.array(
        [[p.x, p.y, p.z] for p in fixer.positions.value_in_unit(unit.nanometer)],
        dtype=float,
    )
    all_pos_nm = np.vstack([rec_pos_nm, lig_xyz_nm])

    # Identify pocket CAs (<= 1.0 nm from initial ligand) and heavy protein atoms in pocket (<= 0.8 nm)
    lig_heavy_pts = all_pos_nm[lig_heavy_sys]
    pocket_ca_idx: list[int] = []
    distant_ca_idx: list[int] = []
    rec_heavy_by_res: list[tuple[str, list[int]]] = []

    for res in fixer.topology.residues():
        res_label = f"{res.name}{res.id}"
        heavy_idx = [a.index for a in res.atoms() if a.element is not None and a.element.symbol != "H"]
        if heavy_idx:
            pts = rec_pos_nm[heavy_idx]
            min_d = float(np.linalg.norm(pts[:, None, :] - lig_heavy_pts[None, :, :], axis=2).min())
            if min_d <= 0.90:
                rec_heavy_by_res.append((res_label, heavy_idx))
        for a in res.atoms():
            if a.name == "CA":
                d_lig = float(np.linalg.norm(lig_heavy_pts - rec_pos_nm[a.index], axis=1).min())
                if d_lig <= 1.0:
                    pocket_ca_idx.append(a.index)
                else:
                    distant_ca_idx.append(a.index)

    # Gentle harmonic restraint on distant CA (> 10 A) so pocket stays 100% flexible without global drift
    if distant_ca_idx:
        restraint = openmm.CustomExternalForce("0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
        restraint.addGlobalParameter("k", 200.0)
        restraint.addPerParticleParameter("x0")
        restraint.addPerParticleParameter("y0")
        restraint.addPerParticleParameter("z0")
        for idx in distant_ca_idx:
            x0, y0, z0 = rec_pos_nm[idx]
            restraint.addParticle(idx, [float(x0), float(y0), float(z0)])
        system.addForce(restraint)

    # 3. Run 1 or more replicates on fastest platform
    replicates = max(1, int(replicates))
    steps_per_sample = 1000  # 2 ps
    n_samples = max(5, int(round(ps / 2.0)))

    rep_means: list[float] = []
    rep_finals: list[float] = []
    rep_maxes: list[float] = []
    all_contact_counts: list[int] = []
    interaction_vals: list[float] = []
    plat_label = ""

    for rep in range(replicates):
        seed = 42 + rep * 137
        integrator = openmm.LangevinMiddleIntegrator(
            temp_k * unit.kelvin,
            1.0 / unit.picosecond,
            0.002 * unit.picoseconds,
        )
        integrator.setRandomNumberSeed(seed)
        platform, props = _select_platform(platform_pref)
        try:
            context = openmm.Context(system, integrator, platform, props)
        except Exception:
            platform = openmm.Platform.getPlatformByName("CPU")
            context = openmm.Context(system, integrator, platform)

        if not plat_label:
            device_name = ""
            if platform.getName() in ("CUDA", "OpenCL"):
                try:
                    device_name = platform.getPropertyValue(context, "DeviceName")
                except Exception:
                    device_name = ""
            plat_label = f"{platform.getName()}" + (f" ({device_name})" if device_name else "")

        context.setPositions(all_pos_nm * unit.nanometer)
        openmm.LocalEnergyMinimizer.minimize(context, maxIterations=500)
        context.setVelocitiesToTemperature(temp_k * unit.kelvin, seed)

        # 5 ps thermalization
        integrator.step(2500)

        state_ref = context.getState(getPositions=True)
        ref_pos_A = state_ref.getPositions(asNumpy=True).value_in_unit(unit.angstrom)
        ref_pocket_ca_A = ref_pos_A[pocket_ca_idx] if pocket_ca_idx else ref_pos_A[:10]
        ref_lig_heavy_A = ref_pos_A[lig_heavy_sys]

        rmsds_A: list[float] = []
        for _ in range(n_samples):
            integrator.step(steps_per_sample)
            pos_A = context.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(unit.angstrom)
            cur_lig_A = pos_A[lig_heavy_sys]
            if pocket_ca_idx:
                aligned_lig_A = _kabsch_align(pos_A[pocket_ca_idx], ref_pocket_ca_A, cur_lig_A)
            else:
                aligned_lig_A = cur_lig_A
            rmsd = float(np.sqrt(np.mean(np.sum((aligned_lig_A - ref_lig_heavy_A) ** 2, axis=1))))
            rmsds_A.append(rmsd)

            n_res_contacts = 0
            for _, r_heavy in rec_heavy_by_res:
                d_min = float(np.linalg.norm(pos_A[r_heavy][:, None, :] - cur_lig_A[None, :, :], axis=2).min())
                if d_min <= 4.5:
                    n_res_contacts += 1
            all_contact_counts.append(n_res_contacts)

        # End-of-trajectory OBC2 interaction energy proxy: E_complex - E_separated
        try:
            st_e = context.getState(getPositions=True, getEnergy=True)
            e_complex = st_e.getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
            pos_end_nm = st_e.getPositions(asNumpy=True).value_in_unit(unit.nanometer).copy()
            pos_sep_nm = pos_end_nm.copy()
            pos_sep_nm[lig_indices, 0] += 50.0
            context.setPositions(pos_sep_nm * unit.nanometer)
            e_sep = context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
            de_kcal = (e_complex - e_sep) / 4.184
            if math.isfinite(de_kcal) and -250.0 <= de_kcal <= 100.0:
                interaction_vals.append(de_kcal)
        except Exception:
            pass

        del context, integrator
        rep_means.append(float(np.mean(rmsds_A)))
        rep_finals.append(float(rmsds_A[-1]))
        rep_maxes.append(float(np.max(rmsds_A)))

    rmsd_mean = round(float(np.mean(rep_means)), 3)
    rmsd_std = round(float(np.std(rep_means)), 3) if replicates > 1 else 0.0
    rmsd_final = round(float(np.mean(rep_finals)), 3)
    rmsd_max = round(float(np.max(rep_maxes)), 3)
    persistence_pct = round(100.0 * sum(1 for c in all_contact_counts if c >= 6) / len(all_contact_counts), 1)
    contacts_mean = round(float(np.mean(all_contact_counts)), 1)
    interaction_kcal = round(float(np.mean(interaction_vals)), 2) if interaction_vals else None

    if rmsd_mean <= 3.0 and persistence_pct >= 80.0:
        verdict = "STABLE_BINDER"
    elif rmsd_mean <= 4.5 and persistence_pct >= 50.0:
        verdict = "MARGINAL_BINDER"
    else:
        verdict = "UNSTABLE_EJECTED"

    per_rep_ps = float(n_samples * 2.0)
    return {
        "id": sub_id,
        "target_id": target_id,
        "mol_id": mol_id,
        "name": name or mol_id,
        "conformation": best_conf.get("pdb_id", ""),
        "verdict": verdict,
        "rmsd_mean_A": rmsd_mean,
        "rmsd_std_A": rmsd_std,
        "rmsd_final_A": rmsd_final,
        "rmsd_max_A": rmsd_max,
        "contact_persistence_pct": persistence_pct,
        "contacts_mean": contacts_mean,
        "duration_ps": per_rep_ps,
        "replicates": replicates,
        "total_ps": round(per_rep_ps * replicates, 1),
        "interaction_kcal": interaction_kcal,
        "temp_k": temp_k,
        "platform": plat_label,
        "elapsed_s": round(time.time() - t0, 2),
        "validated_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def save_gpu_md_result(res: dict) -> None:
    """Upsert a single GPU MD result into state/gpu_md_results.json."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    existing: dict[str, dict] = {}
    if GPU_MD_PATH.exists():
        try:
            existing = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}
    existing[res["id"]] = res
    GPU_MD_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a 3D docking pose using OpenMM 310 K Molecular Dynamics.")
    parser.add_argument("--target", required=True, help="Target ID (e.g. 15pgdh)")
    parser.add_argument("--mol-id", required=True, help="Molecule ID (e.g. BROAD_02565, CHEMBL114536)")
    parser.add_argument("--ps", type=float, default=50.0, help="Production MD length per replicate in ps (default: 50)")
    parser.add_argument("--replicates", type=int, default=1, help="Number of independent MD replicates (default: 1)")
    parser.add_argument("--deep", action="store_true", help="Level-2 deep validation (3x100 ps + ΔE interaction)")
    parser.add_argument("--temp", type=float, default=310.0, help="Temperature in Kelvin (default: 310)")
    parser.add_argument("--platform", default="auto", choices=["auto", "CUDA", "OpenCL", "CPU"])
    args = parser.parse_args()
    if args.deep:
        args.ps = max(args.ps, 100.0)
        args.replicates = max(args.replicates, 3)

    res = validate_candidate_md(
        target_id=args.target,
        mol_id=args.mol_id,
        ps=args.ps,
        temp_k=args.temp,
        platform_pref=args.platform,
        replicates=args.replicates,
    )
    save_gpu_md_result(res)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

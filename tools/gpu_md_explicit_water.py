"""Level-3C Explicit Water (TIP3P + PME + 150 mM NaCl + 310 K NPT) GPU MD validator."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sys
import time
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
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from dock_core import prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock  # noqa: E402
from gpu_md_validate import (  # noqa: E402
    DOCS_POSES_DIR,
    SUBMISSIONS_DIR,
    TARGETS_DIR,
    _append_mmff94_ligand,
    _kabsch_align,
    _pdbqt_to_rdkit_3d,
    _select_platform,
)

RESULTS_DIR = ROOT_DIR / "results"


_ADP_SMILES_CANDIDATES = [
    "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)([O-])OP(=O)([O-])[O-])[C@@H](O)[C@H]1O",
    "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O",
]


def _extract_adp_cofactor(rec_pdb: Path) -> tuple[Chem.Mol, np.ndarray] | tuple[None, None]:
    """Extract bound ADP from receptor PDB and assign RDKit 3D bond orders + Hs."""
    adp_lines = [
        ln for ln in rec_pdb.read_text(encoding="utf-8", errors="replace").splitlines()
        if ln.startswith(("ATOM  ", "HETATM")) and ln[17:20].strip() == "ADP"
    ]
    if not adp_lines:
        return None, None
    pmol = Chem.MolFromPDBBlock("\n".join(adp_lines) + "\nEND\n", sanitize=False, removeHs=True)
    if pmol is None:
        return None, None
    for smi in _ADP_SMILES_CANDIDATES:
        try:
            tmpl = Chem.MolFromSmiles(smi)
            assigned = AllChem.AssignBondOrdersFromTemplate(tmpl, pmol)
            Chem.SanitizeMol(assigned)
            adp_h = Chem.AddHs(assigned, addCoords=True)
            conf = adp_h.GetConformer()
            xyz_nm = np.array([list(conf.GetAtomPosition(i)) for i in range(adp_h.GetNumAtoms())], dtype=float) * 0.1
            return adp_h, xyz_nm
        except Exception:
            continue
    return None, None


def run_explicit_water_md(
    target_id: str,
    mol_id: str,
    smiles: str = "",
    name: str = "",
    pose_pdbqt: str = "",
    ns: float = 5.0,
    temp_k: float = 310.0,
    platform_pref: str = "auto",
    benchmark_speed: bool = False,
    keep_cofactors: bool = True,
) -> dict:
    """Simulate docked pose in explicit TIP3P water + 150 mM NaCl NPT at 310 K."""
    t0 = time.time()
    meta = json.loads((TARGETS_DIR / target_id / "target.json").read_text(encoding="utf-8"))
    sub_id = f"{target_id}_{mol_id}"
    sub_file = SUBMISSIONS_DIR / f"{sub_id}.json"
    if sub_file.exists():
        sub_data = json.loads(sub_file.read_text(encoding="utf-8"))
        smiles = smiles or sub_data.get("smiles", "")
        name = name or sub_data.get("name", mol_id)
        pose_pdbqt = pose_pdbqt or sub_data.get("pose_pdbqt", "")
    if not pose_pdbqt and (DOCS_POSES_DIR / f"{sub_id}.pdbqt").exists():
        pose_pdbqt = (DOCS_POSES_DIR / f"{sub_id}.pdbqt").read_text(encoding="utf-8", errors="replace")

    confs = meta.get("conformations") or []
    if not confs:
        raise RuntimeError(f"No conformations configured for {target_id}")

    # Auto-dock on conf[0] if SMILES supplied without pre-docked pose
    if not pose_pdbqt:
        if not smiles:
            raise FileNotFoundError(f"Missing both pose_pdbqt and smiles for {sub_id}")
        mol_seed = Chem.MolFromSmiles(smiles)
        pdbqt_in, err = prepare_ligand_pdbqt(mol_seed, seed=42)
        if not pdbqt_in:
            raise RuntimeError(f"PDBQT prep failed: {err}")
        dk = run_vina_dock(
            resolve_vina_exe(ROOT_DIR),
            ROOT_DIR / confs[0]["receptor_pdbqt"],
            pdbqt_in,
            confs[0]["box"],
            exhaustiveness=12,
            seed=42,
            cpu=4,
            timeout_s=240,
        )
        if not dk.get("ok"):
            raise RuntimeError(f"Auto-dock failed: {dk.get('error')}")
        pose_pdbqt = dk["pose_pdbqt"]

    mol_h = _pdbqt_to_rdkit_3d(smiles, pose_pdbqt)
    conf = mol_h.GetConformer()
    lig_xyz_A = np.array([list(conf.GetAtomPosition(i)) for i in range(mol_h.GetNumAtoms())], dtype=float)
    lig_center_A = lig_xyz_A.mean(axis=0)
    heavy_mask = np.array([mol_h.GetAtomWithIdx(i).GetSymbol() != "H" for i in range(mol_h.GetNumAtoms())], dtype=bool)
    lig_heavy_nm = lig_xyz_A[heavy_mask] * 0.1

    best_conf = min(
        confs,
        key=lambda c: sum(
            (float(lig_center_A[i]) - float(c["box"][k])) ** 2
            for i, k in enumerate(("center_x", "center_y", "center_z"))
        )
        if c.get("box")
        else 1e9,
    )
    rec_pdb = ROOT_DIR / best_conf["receptor_pdb"]

    adp_h, adp_xyz_nm = (None, None)
    kept_cof = [str(c).upper() for c in (best_conf.get("kept_cofactors") or [])]
    if keep_cofactors and any(c.startswith("ADP") for c in kept_cof):
        adp_h, adp_xyz_nm = _extract_adp_cofactor(rec_pdb)

    fixer = PDBFixer(filename=str(rec_pdb))
    fixer.removeHeterogens(keepWater=False)
    fixer.findMissingResidues()
    fixer.findNonstandardResidues()
    fixer.replaceNonstandardResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.4)

    forcefield = app.ForceField("amber14-all.xml", "amber14/tip3p.xml")
    modeller = app.Modeller(fixer.topology, fixer.positions)
    modeller.addSolvent(
        forcefield,
        model="tip3p",
        padding=0.9 * unit.nanometer,
        ionicStrength=0.15 * unit.molar,
    )

    # Remove water molecules whose oxygen overlaps docked ligand or cofactor heavy atoms (< 0.24 nm)
    clash_pts_nm = lig_heavy_nm
    if adp_h is not None and adp_xyz_nm is not None:
        adp_heavy_mask = np.array([adp_h.GetAtomWithIdx(i).GetSymbol() != "H" for i in range(adp_h.GetNumAtoms())], dtype=bool)
        clash_pts_nm = np.vstack([lig_heavy_nm, adp_xyz_nm[adp_heavy_mask]])
    pos_nm = np.array(modeller.positions.value_in_unit(unit.nanometer), dtype=float)
    clashing_waters = []
    for res in modeller.topology.residues():
        if res.name != "HOH":
            continue
        for at in res.atoms():
            if at.element is not None and at.element.symbol == "O":
                d = np.linalg.norm(clash_pts_nm - pos_nm[at.index], axis=1)
                if float(d.min()) < 0.24:
                    clashing_waters.append(res)
                break
    if clashing_waters:
        modeller.delete(clashing_waters)

    system = forcefield.createSystem(
        modeller.topology,
        nonbondedMethod=app.PME,
        nonbondedCutoff=0.9 * unit.nanometer,
        constraints=app.HBonds,
    )
    n_solv_prot = modeller.topology.getNumAtoms()
    ca_indices = [a.index for a in modeller.topology.atoms() if a.name == "CA"]
    heavy_lig_count = int(heavy_mask.sum())

    solv_pos_nm = np.array(modeller.positions.value_in_unit(unit.nanometer), dtype=float)
    lig_xyz_nm = lig_xyz_A * 0.1
    cofactor_retained = None
    if adp_h is not None and adp_xyz_nm is not None:
        adp_indices = _append_mmff94_ligand(system, adp_h, adp_xyz_nm)
        adp_restraint = openmm.CustomExternalForce("0.5*k_adp*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
        adp_restraint.addGlobalParameter("k_adp", 200.0)
        adp_restraint.addPerParticleParameter("x0")
        adp_restraint.addPerParticleParameter("y0")
        adp_restraint.addPerParticleParameter("z0")
        for i_local, sys_idx in enumerate(adp_indices):
            if adp_h.GetAtomWithIdx(i_local).GetSymbol() != "H":
                xyz = adp_xyz_nm[i_local]
                adp_restraint.addParticle(sys_idx, [float(xyz[0]), float(xyz[1]), float(xyz[2])])
        system.addForce(adp_restraint)
        cofactor_retained = "ADP"

    lig_indices = _append_mmff94_ligand(system, mol_h, lig_xyz_nm)

    # Soft harmonic restraint on CA atoms keeps protein folded gently during simulation
    k_restraint = 25.0  # kJ/(mol*nm^2) ~ weak physiological scaffold hold
    restraint = openmm.CustomExternalForce("0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
    restraint.addGlobalParameter("k", k_restraint)
    restraint.addPerParticleParameter("x0")
    restraint.addPerParticleParameter("y0")
    restraint.addPerParticleParameter("z0")
    for idx in ca_indices:
        xyz = solv_pos_nm[idx]
        restraint.addParticle(idx, [float(xyz[0]), float(xyz[1]), float(xyz[2])])
    system.addForce(restraint)
    system.addForce(openmm.MonteCarloBarostat(1.0 * unit.bar, temp_k * unit.kelvin, 25))

    pos_blocks = [solv_pos_nm]
    if adp_h is not None and adp_xyz_nm is not None:
        pos_blocks.append(adp_xyz_nm)
    pos_blocks.append(lig_xyz_nm)
    all_pos_nm = np.vstack(pos_blocks)
    total_atoms = int(all_pos_nm.shape[0])

    plat, props = _select_platform(platform_pref)
    plat_name = plat.getName()

    ext_top = app.Topology()
    ext_top.setPeriodicBoxVectors(modeller.topology.getPeriodicBoxVectors())
    atom_map = {}
    for ch in modeller.topology.chains():
        nc = ext_top.addChain(ch.id)
        for res in ch.residues():
            nr = ext_top.addResidue(res.name, nc, res.id)
            for at in res.atoms():
                atom_map[at] = ext_top.addAtom(at.name, at.element, nr)
    for b in modeller.topology.bonds():
        ext_top.addBond(atom_map[b[0]], atom_map[b[1]])
    if adp_h is not None:
        adp_ch = ext_top.addChain("B")
        adp_res = ext_top.addResidue("ADP", adp_ch, "1")
        adp_atoms_top = []
        for i in range(adp_h.GetNumAtoms()):
            sym = adp_h.GetAtomWithIdx(i).GetSymbol()
            elem = app.Element.getBySymbol(sym)
            adp_atoms_top.append(ext_top.addAtom(f"{sym}{i+1}", elem, adp_res))
        for b in adp_h.GetBonds():
            ext_top.addBond(adp_atoms_top[b.GetBeginAtomIdx()], adp_atoms_top[b.GetEndAtomIdx()])
    lig_ch = ext_top.addChain("Z")
    lig_res = ext_top.addResidue("UNL", lig_ch, "1")
    lig_atoms_top = []
    for i in range(mol_h.GetNumAtoms()):
        sym = mol_h.GetAtomWithIdx(i).GetSymbol()
        elem = app.Element.getBySymbol(sym)
        lig_atoms_top.append(ext_top.addAtom(f"{sym}{i+1}", elem, lig_res))
    for b in mol_h.GetBonds():
        ext_top.addBond(lig_atoms_top[b.GetBeginAtomIdx()], lig_atoms_top[b.GetEndAtomIdx()])

    integrator = openmm.LangevinMiddleIntegrator(
        temp_k * unit.kelvin, 1.0 / unit.picosecond, 0.002 * unit.picosecond
    )
    sim = app.Simulation(ext_top, system, integrator, plat, props)
    sim.context.setPositions(all_pos_nm * unit.nanometer)
    sim.minimizeEnergy(maxIterations=1000)
    sim.context.setVelocitiesToTemperature(temp_k * unit.kelvin)

    # 10 ps NPT equilibration
    sim.step(5000)

    prod_ps = 50.0 if benchmark_speed else float(ns) * 1000.0
    dt_ps = 0.002
    total_steps = max(5000, int(round(prod_ps / dt_ps)))
    sample_interval = max(250, total_steps // 100)
    n_blocks = max(1, total_steps // sample_interval)
    log_every = max(1, n_blocks // 10)

    ref_ca_A = solv_pos_nm[ca_indices] * 10.0
    ref_lig_A = lig_xyz_A[heavy_mask]

    # Identify pocket protein heavy atoms for contact persistence
    pocket_res_nums = {
        int("".join(ch for ch in r.split("_")[0] if ch.isdigit()))
        for r in (best_conf.get("pocket_residues") or [])
        if any(ch.isdigit() for ch in r.split("_")[0])
    }
    pocket_heavy_idx = [
        a.index
        for a in modeller.topology.atoms()
        if a.residue.name not in ("HOH", "NA", "CL")
        and a.element is not None
        and a.element.symbol != "H"
        and (not pocket_res_nums or int("".join(ch for ch in a.residue.id if ch.isdigit()) or -1) in pocket_res_nums)
    ]

    lig_heavy_idx = np.array([lig_indices[i] for i in range(len(heavy_mask)) if heavy_mask[i]], dtype=int)

    rmsd_series = []
    contact_counts = []
    t_prod0 = time.time()
    for blk_idx in range(n_blocks):
        sim.step(sample_interval)
        st = sim.context.getState(getPositions=True, enforcePeriodicBox=False)
        coords_A = np.array(st.getPositions(asNumpy=True).value_in_unit(unit.angstrom), dtype=float)
        # Apply minimum-image convention to keep ligand in the same periodic image as the binding pocket
        box_mat_A = np.array(st.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.angstrom), dtype=float)
        box_diag_A = np.diag(box_mat_A)
        ref_center_A = coords_A[pocket_heavy_idx].mean(axis=0) if pocket_heavy_idx else coords_A[ca_indices].mean(axis=0)
        lig_center_cur_A = coords_A[lig_heavy_idx].mean(axis=0)
        shift_A = np.round((ref_center_A - lig_center_cur_A) / box_diag_A) * box_diag_A
        lig_coords_unwrapped_A = coords_A[lig_heavy_idx] + shift_A

        aligned_lig = _kabsch_align(coords_A[ca_indices], ref_ca_A, lig_coords_unwrapped_A)
        rmsd = float(np.sqrt(((aligned_lig - ref_lig_A) ** 2).sum(axis=1).mean()))
        rmsd_series.append(round(rmsd, 3))
        n_c = 0
        if pocket_heavy_idx:
            dmat = np.linalg.norm(
                coords_A[pocket_heavy_idx][:, None, :] - lig_coords_unwrapped_A[None, :, :],
                axis=2,
            )
            n_c = int((dmat.min(axis=1) <= 4.5).sum())
            contact_counts.append(n_c)

        if (blk_idx + 1) % log_every == 0 or (blk_idx + 1) == n_blocks:
            elapsed_ps_cur = (blk_idx + 1) * sample_interval * dt_ps
            elapsed_s_cur = max(0.01, time.time() - t_prod0)
            speed_ns_day = (elapsed_ps_cur / 1000.0) / (elapsed_s_cur / 86400.0)
            rem_ps = max(0.0, prod_ps - elapsed_ps_cur)
            eta_min = (rem_ps / 1000.0) / max(0.01, speed_ns_day) * 1440.0
            print(
                f"[{sub_id}] {elapsed_ps_cur:.0f}/{prod_ps:.0f} ps | RMSD={rmsd:.2f} A | contacts={n_c} | {speed_ns_day:.1f} ns/day | ETA {eta_min:.1f} min",
                flush=True,
            )

    t_prod = max(0.01, time.time() - t_prod0)
    ns_per_day = round((prod_ps / 1000.0) / (t_prod / 86400.0), 2)
    eta_5ns_hours = round((5.0 / max(0.01, ns_per_day)) * 24.0, 2)

    rmsd_mean = round(float(np.mean(rmsd_series)), 3)
    rmsd_std = round(float(np.std(rmsd_series)), 3)
    tail_idx = max(0, int(len(rmsd_series) * 0.8))
    rmsd_last1ns = round(float(np.mean(rmsd_series[tail_idx:])), 3)
    rmsd_final = float(rmsd_series[-1])
    persist_pct = round(100.0 * sum(1 for c in contact_counts if c >= 4) / max(1, len(contact_counts)), 1)
    verdict = "STABLE_EXPLICIT" if (rmsd_mean <= 3.0 and persist_pct >= 80.0) else ("MARGINAL_EXPLICIT" if rmsd_mean <= 4.5 else "UNSTABLE_EXPLICIT")

    return {
        "id": sub_id,
        "mol_id": mol_id,
        "name": name or mol_id,
        "conformation": best_conf.get("pdb_id", ""),
        "cofactor_retained": cofactor_retained,
        "solvent": "TIP3P_explicit_PME_150mM_NaCl",
        "total_atoms": total_atoms,
        "n_waters_removed_clash": len(clashing_waters),
        "prod_ps": prod_ps,
        "temp_k": temp_k,
        "platform": plat_name,
        "prod_elapsed_s": round(t_prod, 2),
        "total_elapsed_s": round(time.time() - t0, 2),
        "ns_per_day": ns_per_day,
        "eta_5ns_hours": eta_5ns_hours,
        "verdict": verdict,
        "rmsd_mean_A": rmsd_mean,
        "rmsd_std_A": rmsd_std,
        "rmsd_last1ns_mean_A": rmsd_last1ns,
        "rmsd_final_A": rmsd_final,
        "rmsd_max_A": round(float(max(rmsd_series)), 3),
        "contact_persistence_pct": persist_pct,
        "contacts_mean": round(float(np.mean(contact_counts)) if contact_counts else 0.0, 1),
        "heavy_lig_atoms": heavy_lig_count,
        "rmsd_series": rmsd_series,
        "validated_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Level-3C Explicit Water TIP3P GPU MD validator.")
    parser.add_argument("--target", default="15pgdh")
    parser.add_argument("--mol-id", required=True)
    parser.add_argument("--smiles", default="")
    parser.add_argument("--name", default="")
    parser.add_argument("--ns", type=float, default=5.0)
    parser.add_argument("--benchmark-speed", action="store_true", help="Run 50 ps speed test to measure ns/day and 5 ns ETA.")
    parser.add_argument("--platform", default="auto")
    parser.add_argument("--keep-cofactors", action="store_true", help="Retain bound cofactors (e.g. ADP) when present (default behavior).")
    parser.add_argument("--no-keep-cofactors", action="store_true", help="Strip bound cofactors (e.g. ADP) instead of retaining them.")
    parser.add_argument("--out", default="")
    args = parser.parse_args()

    res = run_explicit_water_md(
        target_id=args.target,
        mol_id=args.mol_id,
        smiles=args.smiles,
        name=args.name,
        ns=args.ns,
        platform_pref=args.platform,
        benchmark_speed=args.benchmark_speed,
        keep_cofactors=not args.no_keep_cofactors,
    )
    out_path = Path(args.out) if args.out else (RESULTS_DIR / f"md_explicit_{args.target}_{args.mol_id}.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2), flush=True)


if __name__ == "__main__":
    main()

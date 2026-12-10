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
from typing import Callable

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
from md_checkpoint import (  # noqa: E402
    _aggregate_replicate_records,
    _checkpoint_path,
    _load_md_checkpoint,
    _save_md_checkpoint_atomic,
)

RESULTS_DIR = ROOT_DIR / "results"
CHECKPOINTS_DIR = ROOT_DIR / "state" / "md_checkpoints"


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


def _eval_mmgbsa_obc2(
    fixer_topology: app.Topology,
    adp_h: Chem.Mol | None,
    adp_xyz_nm: np.ndarray | None,
    mol_h: Chem.Mol,
    lig_xyz_nm: np.ndarray,
    plat: openmm.Platform,
    props: dict,
    snapshots_nm: list[np.ndarray],
    sub_id: str,
) -> list[float]:
    """Evaluate single-point OBC2 MM-GBSA interaction energies (kcal/mol) on snapshots."""
    if not snapshots_nm:
        return []
    try:
        gb_ff = app.ForceField("amber14-all.xml", "implicit/obc2.xml")
        gb_system = gb_ff.createSystem(
            fixer_topology,
            nonbondedMethod=app.CutoffNonPeriodic,
            nonbondedCutoff=1.2 * unit.nanometer,
            constraints=app.HBonds,
        )
        if adp_h is not None and adp_xyz_nm is not None:
            _append_mmff94_ligand(gb_system, adp_h, adp_xyz_nm)
        gb_lig_indices = _append_mmff94_ligand(gb_system, mol_h, lig_xyz_nm)
        gb_lig_arr = np.array(gb_lig_indices, dtype=int)
        gb_int = openmm.VerletIntegrator(0.001 * unit.picosecond)
        gb_ctx = openmm.Context(gb_system, gb_int, plat, props)
        de_vals: list[float] = []
        for snap_nm in snapshots_nm:
            gb_ctx.setPositions(snap_nm * unit.nanometer)
            e_complex = gb_ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
            sep_nm = snap_nm.copy()
            sep_nm[gb_lig_arr, 0] += 50.0
            gb_ctx.setPositions(sep_nm * unit.nanometer)
            e_sep = gb_ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
            de_kcal = (e_complex - e_sep) / 4.184
            if np.isfinite(de_kcal) and -250.0 <= de_kcal <= 100.0:
                de_vals.append(float(de_kcal))
        del gb_ctx, gb_int
        return de_vals
    except Exception as exc:
        print(f"[{sub_id}] MM-GBSA OBC2 evaluation skipped: {exc}", flush=True)
        return []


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
    replicates: int = 1,
    seed_base: int = 101,
    cooldown_s: float = 0.0,
    compute_mmgbsa: bool = True,
    checkpoint_dir: Path | None = CHECKPOINTS_DIR,
    on_replicate_done: Callable[[int, int, float], None] | None = None,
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
    else:
        adp_indices = []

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

    prod_ps = 50.0 if benchmark_speed else float(ns) * 1000.0
    dt_ps = 0.002
    eq_steps = 500 if prod_ps < 20.0 else 5000
    total_steps = max(250, int(round(prod_ps / dt_ps)))
    n_target_blocks = min(100, max(5, total_steps // 100))
    sample_interval = max(50, total_steps // n_target_blocks)
    n_blocks = max(1, total_steps // sample_interval)
    log_every = max(1, n_blocks // 10)
    n_reps = max(1, int(replicates))

    ref_ca_A = solv_pos_nm[ca_indices] * 10.0
    ref_lig_A = lig_xyz_A[heavy_mask]

    # Identify pocket protein heavy atoms & polar heavy atoms (for H-bond occupancy proxy)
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
    pocket_polar_by_res: dict[str, list[int]] = {}
    for a in modeller.topology.atoms():
        if a.residue.name in ("HOH", "NA", "CL") or a.element is None:
            continue
        if a.element.symbol not in ("N", "O", "S"):
            continue
        rnum = int("".join(ch for ch in a.residue.id if ch.isdigit()) or -1)
        if pocket_res_nums and rnum not in pocket_res_nums:
            continue
        rlabel = f"{a.residue.name}{a.residue.id}_{a.residue.chain.id}"
        pocket_polar_by_res.setdefault(rlabel, []).append(a.index)

    lig_indices_arr = np.array(lig_indices, dtype=int)
    lig_heavy_local = np.array(heavy_mask, dtype=bool)
    lig_polar_local = np.array(
        [mol_h.GetAtomWithIdx(i).GetSymbol() in ("N", "O", "F", "S") for i in range(mol_h.GetNumAtoms())],
        dtype=bool,
    )
    prot_non_solvent_idx = np.array(
        [a.index for a in modeller.topology.atoms() if a.residue.name not in ("HOH", "NA", "CL")],
        dtype=int,
    )
    adp_indices_arr = np.array(adp_indices, dtype=int)

    ckpt_path: Path | None = None
    ckpt_meta: dict = {}
    completed_reps: dict[str, dict] = {}
    if checkpoint_dir is not None and not benchmark_speed:
        ckpt_meta = {
            "sub_id": sub_id,
            "conformation": best_conf.get("pdb_id", ""),
            "prod_ps": float(prod_ps),
            "replicates": int(n_reps),
            "seed_base": int(seed_base),
            "temp_k": float(temp_k),
            "total_atoms": int(total_atoms),
            "compute_mmgbsa": bool(compute_mmgbsa),
        }
        ckpt_path = _checkpoint_path(Path(checkpoint_dir), sub_id, prod_ps, n_reps)
        completed_reps = _load_md_checkpoint(ckpt_path, ckpt_meta)

    rep_records: list[dict] = []
    for rep_idx in range(n_reps):
        rep_key = str(rep_idx)
        if rep_key in completed_reps:
            rec = completed_reps[rep_key]
            rep_records.append(rec)
            print(
                f"[{sub_id}] Restored replicate {rep_idx + 1}/{n_reps} from checkpoint "
                f"(RMSD={float(rec.get('rep_mean_A', 0.0)):.3f} A, {float(rec.get('elapsed_s', 0.0)):.0f}s)",
                flush=True,
            )
            if on_replicate_done is not None:
                on_replicate_done(rep_idx + 1, n_reps, float(rec.get("rep_mean_A", 0.0)))
            continue

        rep_seed = int(seed_base) + rep_idx * 1000
        integrator = openmm.LangevinMiddleIntegrator(
            temp_k * unit.kelvin, 1.0 / unit.picosecond, dt_ps * unit.picosecond
        )
        integrator.setRandomNumberSeed(rep_seed)
        sim = app.Simulation(ext_top, system, integrator, plat, props)
        sim.context.setPositions(all_pos_nm * unit.nanometer)
        sim.minimizeEnergy(maxIterations=1000)
        sim.context.setVelocitiesToTemperature(temp_k * unit.kelvin, rep_seed)
        sim.step(eq_steps)

        rep_rmsds: list[float] = []
        rep_contacts: list[int] = []
        rep_hbond_hits: dict[str, int] = {}
        rep_frames_with_hbond = 0
        rep_total_frames = 0
        rep_snap_candidates: list[np.ndarray] = []
        snap_start_blk = n_blocks // 2
        t_prod0 = time.time()
        for blk_idx in range(n_blocks):
            sim.step(sample_interval)
            st = sim.context.getState(getPositions=True, enforcePeriodicBox=False)
            coords_nm = np.array(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer), dtype=float)
            coords_A = coords_nm * 10.0
            box_mat_A = np.array(st.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.angstrom), dtype=float)
            box_diag_A = np.diag(box_mat_A)
            ref_center_A = coords_A[pocket_heavy_idx].mean(axis=0) if pocket_heavy_idx else coords_A[ca_indices].mean(axis=0)

            lig_all_cur_A = coords_A[lig_indices_arr]
            lig_center_cur_A = lig_all_cur_A[lig_heavy_local].mean(axis=0)
            shift_A = np.round((ref_center_A - lig_center_cur_A) / box_diag_A) * box_diag_A
            lig_all_unwrapped_A = lig_all_cur_A + shift_A
            lig_coords_unwrapped_A = lig_all_unwrapped_A[lig_heavy_local]

            aligned_lig = _kabsch_align(coords_A[ca_indices], ref_ca_A, lig_coords_unwrapped_A)
            rmsd = float(np.sqrt(((aligned_lig - ref_lig_A) ** 2).sum(axis=1).mean()))
            rep_rmsds.append(round(rmsd, 3))

            n_c = 0
            if pocket_heavy_idx:
                dmat = np.linalg.norm(
                    coords_A[pocket_heavy_idx][:, None, :] - lig_coords_unwrapped_A[None, :, :],
                    axis=2,
                )
                n_c = int((dmat.min(axis=1) <= 4.5).sum())
                rep_contacts.append(n_c)

            if lig_polar_local.any() and pocket_polar_by_res:
                lig_polar_A = lig_all_unwrapped_A[lig_polar_local]
                any_hb = False
                for rlabel, r_idx_list in pocket_polar_by_res.items():
                    d_hb = np.linalg.norm(coords_A[r_idx_list][:, None, :] - lig_polar_A[None, :, :], axis=2)
                    if float(d_hb.min()) <= 3.5:
                        rep_hbond_hits[rlabel] = rep_hbond_hits.get(rlabel, 0) + 1
                        any_hb = True
                if any_hb:
                    rep_frames_with_hbond += 1
            rep_total_frames += 1

            if compute_mmgbsa and blk_idx >= snap_start_blk:
                blocks_nm = [coords_nm[prot_non_solvent_idx]]
                if adp_indices_arr.size > 0:
                    adp_cur_nm = coords_nm[adp_indices_arr]
                    adp_shift_nm = (
                        np.round((ref_center_A * 0.1 - adp_cur_nm.mean(axis=0)) / (box_diag_A * 0.1))
                        * (box_diag_A * 0.1)
                    )
                    blocks_nm.append(adp_cur_nm + adp_shift_nm)
                blocks_nm.append(lig_all_unwrapped_A * 0.1)
                rep_snap_candidates.append(np.vstack(blocks_nm))

            if (blk_idx + 1) % log_every == 0 or (blk_idx + 1) == n_blocks:
                elapsed_ps_cur = (blk_idx + 1) * sample_interval * dt_ps
                elapsed_s_cur = max(0.01, time.time() - t_prod0)
                speed_ns_day = (elapsed_ps_cur / 1000.0) / (elapsed_s_cur / 86400.0)
                rem_ps = max(0.0, prod_ps - elapsed_ps_cur)
                eta_min = (rem_ps / 1000.0) / max(0.01, speed_ns_day) * 1440.0
                rep_tag = f" r{rep_idx + 1}/{n_reps}" if n_reps > 1 else ""
                print(
                    f"[{sub_id}{rep_tag}] {elapsed_ps_cur:.0f}/{prod_ps:.0f} ps | RMSD={rmsd:.2f} A | contacts={n_c} | {speed_ns_day:.1f} ns/day | ETA {eta_min:.1f} min",
                    flush=True,
                )

        rep_elapsed_s = max(0.01, time.time() - t_prod0)
        del sim, integrator

        rep_de_vals: list[float] = []
        if compute_mmgbsa and rep_snap_candidates:
            stride = max(1, len(rep_snap_candidates) // 10)
            rep_de_vals = _eval_mmgbsa_obc2(
                fixer.topology,
                adp_h,
                adp_xyz_nm,
                mol_h,
                lig_xyz_nm,
                plat,
                props,
                rep_snap_candidates[::stride][:10],
                sub_id,
            )

        rep_tail_idx = max(0, int(len(rep_rmsds) * 0.8))
        rec = {
            "rep_rmsds": rep_rmsds,
            "rep_mean_A": round(float(np.mean(rep_rmsds)), 3),
            "rep_final_A": float(rep_rmsds[-1]),
            "rep_max_A": float(max(rep_rmsds)),
            "rep_tail_A": float(np.mean(rep_rmsds[rep_tail_idx:])),
            "contact_counts": rep_contacts,
            "hbond_res_hits": rep_hbond_hits,
            "frames_with_hbond": rep_frames_with_hbond,
            "total_frames": rep_total_frames,
            "mmgbsa_de_kcal": rep_de_vals,
            "elapsed_s": round(rep_elapsed_s, 2),
        }
        rep_records.append(rec)
        if ckpt_path is not None:
            completed_reps[rep_key] = rec
            _save_md_checkpoint_atomic(ckpt_path, ckpt_meta, completed_reps)
        if on_replicate_done is not None:
            on_replicate_done(rep_idx + 1, n_reps, float(rec["rep_mean_A"]))

        if cooldown_s > 0.0 and (rep_idx + 1) < n_reps:
            print(f"[{sub_id}] Thermal cooldown {cooldown_s:.0f}s before replicate {rep_idx + 2}/{n_reps}...", flush=True)
            time.sleep(cooldown_s)

    agg = _aggregate_replicate_records(rep_records, n_reps=n_reps, prod_ps=prod_ps)
    if ckpt_path is not None:
        ckpt_path.unlink(missing_ok=True)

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
        "total_ps": agg["total_prod_ps"],
        "replicates": n_reps,
        "replicate_rmsd_means_A": agg["rep_means_A"],
        "temp_k": temp_k,
        "platform": plat_name,
        "prod_elapsed_s": agg["t_prod_total"],
        "total_elapsed_s": round(time.time() - t0, 2),
        "ns_per_day": agg["ns_per_day"],
        "eta_5ns_hours": agg["eta_5ns_hours"],
        "verdict": agg["verdict"],
        "rmsd_mean_A": agg["rmsd_mean"],
        "rmsd_std_A": agg["rmsd_std"],
        "rmsd_last1ns_mean_A": agg["rmsd_last1ns"],
        "rmsd_final_A": agg["rmsd_final"],
        "rmsd_max_A": agg["rmsd_max"],
        "contact_persistence_pct": agg["persist_pct"],
        "contacts_mean": agg["contacts_mean"],
        "hbond_occupancy_pct": agg["hbond_occupancy_pct"],
        "top_hbonds": agg["top_hbonds"],
        "mmgbsa_kcal_mean": agg["mmgbsa_kcal_mean"],
        "mmgbsa_kcal_std": agg["mmgbsa_kcal_std"],
        "interaction_kcal": agg["mmgbsa_kcal_mean"],
        "heavy_lig_atoms": heavy_lig_count,
        "rmsd_series": agg["all_rmsd_series"],
        "validated_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Level-3C Explicit Water TIP3P GPU MD validator.")
    parser.add_argument("--target", default="15pgdh")
    parser.add_argument("--mol-id", required=True)
    parser.add_argument("--smiles", default="")
    parser.add_argument("--name", default="")
    parser.add_argument("--ns", type=float, default=5.0)
    parser.add_argument("--replicates", type=int, default=1)
    parser.add_argument("--cooldown-s", type=float, default=0.0)
    parser.add_argument("--no-mmgbsa", action="store_true", help="Skip end-of-run OBC2 MM-GBSA interaction evaluation.")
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
        replicates=args.replicates,
        cooldown_s=args.cooldown_s,
        compute_mmgbsa=not args.no_mmgbsa,
    )
    out_path = Path(args.out) if args.out else (RESULTS_DIR / f"md_explicit_{args.target}_{args.mol_id}.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2), flush=True)


if __name__ == "__main__":
    main()

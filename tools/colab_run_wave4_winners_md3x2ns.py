"""Level-3C explicit-water (TIP3P + PME + 150 mM NaCl + 310 K NPT) GPU MD runner for Wave 4 winners."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUT = "/content/md_explicit_3x2ns_wave4_winners.json"
MD_PYTHON = Path("/content/md_venv/bin/python")

# (target_id, mol_id, name, smiles)
WINNERS: list[tuple[str, str, str, str]] = [
    ("cd38", "OTCC_10429214", "Dioxinodehydroeckol", "Oc1cc(O)c2oc3cc(O)c4oc5cc(O)cc(O)c5oc4c3oc2c1"),
    ("hsd11b1", "OTCC_452967", "Steviol", "C=C1C[C@@]23CC[C@H]4[C@@](C)(CCC[C@@]4(C)C(=O)O)[C@@H]2CC[C@]1(O)C3"),
    ("nlrp3", "BROAD_00407", "aprepitant", "C[C@@H](O[C@H]1OCCN(Cc2n[nH]c(=O)[nH]2)[C@H]1c1ccc(F)cc1)c1cc(C(F)(F)F)cc(C(F)(F)F)c1"),
]


def _run(cmd: list[str], cwd: Path | None = None) -> None:
    print(f"+ {' '.join(cmd)}", flush=True)
    proc = subprocess.Popen(
        cmd,
        cwd=str(cwd) if cwd else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    assert proc.stdout is not None
    for line in proc.stdout:
        print(line, end="", flush=True)
    rc = proc.wait()
    if rc != 0:
        raise subprocess.CalledProcessError(rc, cmd)


def _load_pose_pdbqt(tid: str, mol_id: str) -> str:
    sub_json = ROOT_DIR / "submissions" / f"{tid}_{mol_id}.json"
    if sub_json.exists():
        sub = json.loads(sub_json.read_text(encoding="utf-8"))
        pose_pdbqt = sub.get("pose_pdbqt") or ""
        if pose_pdbqt:
            return pose_pdbqt
    pose_file = ROOT_DIR / "docs" / "poses" / f"{tid}_{mol_id}.pdbqt"
    if pose_file.exists():
        return pose_file.read_text(encoding="utf-8")
    raise FileNotFoundError(f"Missing pose_pdbqt in {sub_json} and {pose_file}")


def _dry_run(ns: float, replicates: int) -> None:
    import numpy as np

    sys.path.insert(0, str(ROOT_DIR / "src"))
    sys.path.insert(0, str(ROOT_DIR / "tools"))
    from gpu_md_validate import _pdbqt_to_rdkit_3d

    for tid, mol_id, name, smiles in WINNERS:
        target_json = ROOT_DIR / "targets" / tid / "target.json"
        if not target_json.exists():
            raise FileNotFoundError(f"Missing target.json: {target_json}")
        meta = json.loads(target_json.read_text(encoding="utf-8"))
        confs = meta.get("conformations") or []
        assert confs, f"No conformations configured in {target_json}"
        for c in confs:
            rec_pdb = ROOT_DIR / "targets" / tid / f"{c['pdb_id']}_receptor.pdb"
            if not rec_pdb.exists():
                raise FileNotFoundError(f"Missing receptor PDB: {rec_pdb}")

        pose_pdbqt = _load_pose_pdbqt(tid, mol_id)
        mol_h = _pdbqt_to_rdkit_3d(smiles, pose_pdbqt)
        conf = mol_h.GetConformer()
        coords = np.array([list(conf.GetAtomPosition(i)) for i in range(mol_h.GetNumAtoms())], dtype=float)
        assert np.all(np.isfinite(coords)), f"Non-finite ligand coordinates for {tid}_{mol_id}"
        heavy_n = sum(1 for a in mol_h.GetAtoms() if a.GetSymbol() != "H")

        center_A = coords.mean(axis=0)
        best_conf = min(
            confs,
            key=lambda c: sum((float(center_A[i]) - float(c["box"][k])) ** 2 for i, k in enumerate(("center_x", "center_y", "center_z"))),
        )
        print(
            f"Dry-run OK: {tid}_{mol_id} ({name}) | heavy_atoms={heavy_n} | total_atoms={mol_h.GetNumAtoms()} "
            f"| best_conf={best_conf.get('pdb_id')} | kept_cofactors={best_conf.get('kept_cofactors')} "
            f"| budget={replicates}x{ns}ns"
        )


def _run_worker(ns: float, replicates: int, out_json: Path) -> None:
    sys.path.insert(0, str(ROOT_DIR / "src"))
    sys.path.insert(0, str(ROOT_DIR / "tools"))
    import openmm
    from gpu_md_explicit_water import RESULTS_DIR, run_explicit_water_md

    plats = [openmm.Platform.getPlatform(i).getName() for i in range(openmm.Platform.getNumPlatforms())]
    print("OPENMM_PLATS:", plats, flush=True)
    assert any(p in plats for p in ("CUDA", "OpenCL")), f"No GPU OpenMM platform available: {plats}"

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    compacts: dict[str, Any] = {}

    for tid, mol_id, name, smiles in WINNERS:
        print(f"\n=== Starting {replicates}x{ns} ns Explicit-Water MD for {tid}_{mol_id} ({name}) ===", flush=True)
        res: dict[str, Any] = run_explicit_water_md(
            target_id=tid,
            mol_id=mol_id,
            smiles=smiles,
            name=name,
            ns=ns,
            replicates=replicates,
            seed_base=101,
            platform_pref="auto",
            compute_mmgbsa=True,
        )
        indiv_name = f"md_explicit_3x2ns_{tid}_{mol_id}.json"
        (out_json.parent / indiv_name).write_text(json.dumps(res, indent=2), encoding="utf-8")
        (RESULTS_DIR / indiv_name).write_text(json.dumps(res, indent=2), encoding="utf-8")
        compacts[f"{tid}_{mol_id}"] = {k: v for k, v in res.items() if k != "rmsd_series"}

    out_json.write_text(json.dumps(compacts, indent=2), encoding="utf-8")
    (RESULTS_DIR / out_json.name).write_text(json.dumps(compacts, indent=2), encoding="utf-8")

    print(f"\n=== Wave 4 Winners {replicates}x{ns} ns Explicit-Water MD Summary ===", flush=True)
    for key, r in compacts.items():
        print(
            f"{key:24s} ({r.get('name')}) | verdict={r.get('verdict')} | rmsd={r.get('rmsd_mean_A')}±{r.get('rmsd_std_A')} A "
            f"| reps={r.get('replicate_rmsd_means_A')} | contacts={r.get('contact_persistence_pct')}% "
            f"| hbond={r.get('hbond_occupancy_pct')}% | mmgbsa={r.get('mmgbsa_kcal_mean')} kcal/mol "
            f"| speed={r.get('ns_per_day')} ns/day",
            flush=True,
        )
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compacts, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run 3x2 ns explicit-water MD for Wave 4 winners.")
    parser.add_argument("--ns", type=float, default=2.0, help="Production ns per replicate (default: 2.0).")
    parser.add_argument("--replicates", type=int, default=3, help="Number of independent replicates (default: 3).")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Combined compact JSON output file path.")
    parser.add_argument("--dry-run", action="store_true", help="Validate receptors, poses, and coordinates locally.")
    parser.add_argument("--worker", action="store_true", help="Internal worker entrypoint inside md_venv.")
    args = parser.parse_args()

    out_json = Path(args.out)
    if args.dry_run:
        _dry_run(ns=args.ns, replicates=args.replicates)
        return

    if args.worker:
        _run_worker(ns=args.ns, replicates=args.replicates, out_json=out_json)
        return

    _run(["nvidia-smi"])
    worker_args = [
        "-u",
        str(Path(__file__).resolve()),
        "--worker",
        "--ns",
        str(args.ns),
        "--replicates",
        str(args.replicates),
        "--out",
        str(out_json),
    ]
    if not MD_PYTHON.exists():
        uv_bin = shutil.which("uv")
        py312 = shutil.which("python3.12")
        if uv_bin and py312:
            print(f"Creating /content/md_venv via uv ({py312})...", flush=True)
            _run([uv_bin, "venv", "--python", py312, "/content/md_venv"])
            try:
                _run([
                    uv_bin,
                    "pip",
                    "install",
                    "-q",
                    "--python",
                    str(MD_PYTHON),
                    "openmm[cuda12]",
                    "pdbfixer",
                    "rdkit",
                    "numpy",
                    "meeko",
                    "scipy",
                    "gemmi",
                    "requests",
                ])
            except subprocess.CalledProcessError:
                print("openmm[cuda12] failed, falling back to openmm...", flush=True)
                _run([
                    uv_bin,
                    "pip",
                    "install",
                    "-q",
                    "--python",
                    str(MD_PYTHON),
                    "openmm",
                    "pdbfixer",
                    "rdkit",
                    "numpy",
                    "meeko",
                    "scipy",
                    "gemmi",
                    "requests",
                ])
        else:
            try:
                _run([
                    sys.executable,
                    "-m",
                    "pip",
                    "install",
                    "-q",
                    "openmm[cuda12]",
                    "pdbfixer",
                    "rdkit",
                    "numpy",
                    "meeko",
                    "scipy",
                    "gemmi",
                    "requests",
                ])
            except subprocess.CalledProcessError:
                print("openmm[cuda12] failed, falling back to openmm...", flush=True)
                _run([
                    sys.executable,
                    "-m",
                    "pip",
                    "install",
                    "-q",
                    "openmm",
                    "pdbfixer",
                    "rdkit",
                    "numpy",
                    "meeko",
                    "scipy",
                    "gemmi",
                    "requests",
                ])
            _run([sys.executable, *worker_args], cwd=ROOT_DIR)
            return

    _run([str(MD_PYTHON), *worker_args], cwd=ROOT_DIR)


if __name__ == "__main__":
    main()

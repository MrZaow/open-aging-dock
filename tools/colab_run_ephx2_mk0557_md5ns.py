"""Level-3C explicit-water (TIP3P + PME + 150 mM NaCl + 310 K NPT) GPU MD runner for MK-0557 on EPHX2."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
TARGET_ID = "ephx2"
MOL_ID = "BROAD_02802"
NAME = "MK-0557"
SMILES = "O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21"
DEFAULT_OUT = "/content/md_explicit_3x2ns_ephx2_BROAD_02802.json"
MD_PYTHON = Path("/content/md_venv/bin/python")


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


def _dry_run(ns: float, replicates: int) -> None:
    import numpy as np

    sys.path.insert(0, str(ROOT_DIR / "src"))
    sys.path.insert(0, str(ROOT_DIR / "tools"))
    from gpu_md_validate import _pdbqt_to_rdkit_3d

    target_json = ROOT_DIR / "targets" / TARGET_ID / "target.json"
    rec_pdb = ROOT_DIR / "targets" / TARGET_ID / "8S77_receptor.pdb"
    sub_json = ROOT_DIR / "submissions" / f"{TARGET_ID}_{MOL_ID}.json"
    for p in (target_json, rec_pdb, sub_json):
        if not p.exists():
            raise FileNotFoundError(f"Missing required input: {p}")

    meta = json.loads(target_json.read_text(encoding="utf-8"))
    confs = meta.get("conformations") or []
    assert confs, "No conformations configured in target.json"
    for c in confs:
        assert not (c.get("kept_cofactors") or []), f"Unexpected cofactors on {c.get('pdb_id')}: {c.get('kept_cofactors')}"

    sub = json.loads(sub_json.read_text(encoding="utf-8"))
    pose_pdbqt = sub.get("pose_pdbqt") or ""
    assert pose_pdbqt, f"Missing pose_pdbqt in {sub_json}"

    mol_h = _pdbqt_to_rdkit_3d(SMILES, pose_pdbqt)
    conf = mol_h.GetConformer()
    coords = np.array([list(conf.GetAtomPosition(i)) for i in range(mol_h.GetNumAtoms())], dtype=float)
    assert np.all(np.isfinite(coords)), "Non-finite ligand coordinates"
    heavy_n = sum(1 for a in mol_h.GetAtoms() if a.GetSymbol() != "H")

    center_A = coords.mean(axis=0)
    best_conf = min(
        confs,
        key=lambda c: sum((float(center_A[i]) - float(c["box"][k])) ** 2 for i, k in enumerate(("center_x", "center_y", "center_z"))),
    )
    print(
        f"Dry-run OK: {TARGET_ID}_{MOL_ID} ({NAME}) | heavy_atoms={heavy_n} | total_atoms={mol_h.GetNumAtoms()} "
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
    res: dict[str, Any] = run_explicit_water_md(
        target_id=TARGET_ID,
        mol_id=MOL_ID,
        smiles=SMILES,
        name=NAME,
        ns=ns,
        replicates=replicates,
        seed_base=101,
        platform_pref="auto",
        compute_mmgbsa=True,
    )
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(res, indent=2), encoding="utf-8")
    (RESULTS_DIR / out_json.name).write_text(json.dumps(res, indent=2), encoding="utf-8")

    compact = {k: v for k, v in res.items() if k != "rmsd_series"}
    print(f"\n=== MK-0557 (EPHX2) {replicates}x{ns} ns Explicit-Water MD Summary ===", flush=True)
    print(
        f"verdict={res.get('verdict')} | rmsd={res.get('rmsd_mean_A')}±{res.get('rmsd_std_A')} A "
        f"| reps={res.get('replicate_rmsd_means_A')} | last1ns={res.get('rmsd_last1ns_mean_A')} A "
        f"| max={res.get('rmsd_max_A')} A | contacts={res.get('contact_persistence_pct')}% "
        f"| mmgbsa={res.get('mmgbsa_kcal_mean')} kcal/mol | hbond={res.get('hbond_occupancy_pct')}% "
        f"| speed={res.get('ns_per_day')} ns/day",
        flush=True,
    )
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compact, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run explicit-water MD for MK-0557 on EPHX2.")
    parser.add_argument("--ns", type=float, default=2.0, help="Production ns per replicate (default: 2.0).")
    parser.add_argument("--replicates", type=int, default=3, help="Number of independent replicates (default: 3).")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output JSON file path.")
    parser.add_argument("--dry-run", action="store_true", help="Validate receptor, pose, and coordinates locally.")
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

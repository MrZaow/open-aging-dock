"""Run remaining Level-3C 5 ns explicit-water TIP3P MD simulations on Google Colab T4."""

from __future__ import annotations

import os
import shutil
import subprocess
import tarfile
from pathlib import Path

OAD_ROOT = Path("/content/oad")
MD_PYTHON = Path("/content/md_venv/bin/python")
WORKER_SCRIPT = OAD_ROOT / "run_md_worker.py"

WORKER_CODE = '''from __future__ import annotations

import json
import sys
import tarfile
import traceback
from datetime import datetime, timezone
from pathlib import Path

OAD_ROOT = Path("/content/oad")
sys.path.insert(0, str(OAD_ROOT / "tools"))
from gpu_md_explicit_water import RESULTS_DIR, run_explicit_water_md

REMAINING = [
    {
        "mol_id": "BROAD_02565",
        "name": "losmapimod",
        "smiles": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
    },
    {
        "mol_id": "BROAD_01797",
        "name": "filgotinib",
        "smiles": "O=C(Nc1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1)C1CC1",
    },
    {
        "mol_id": "AI_PERI_07",
        "name": "AI_PERI_07 (-CONH2)",
        "smiles": "NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1",
    },
]

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
all_done = {}
errors = {}

for idx, cand in enumerate(REMAINING, start=1):
    mol_id = cand["mol_id"]
    out_path = RESULTS_DIR / f"md_explicit_5ns_{mol_id}.json"
    print(f"\\n[{idx}/{len(REMAINING)}] START Colab 5 ns MD: 15pgdh_{mol_id} ({cand['name']})", flush=True)
    try:
        res = run_explicit_water_md(
            target_id="15pgdh",
            mol_id=mol_id,
            smiles=cand["smiles"],
            name=cand["name"],
            ns=5.0,
            platform_pref="auto",
        )
        out_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
        all_done[mol_id] = res
        print(
            f"[{idx}/{len(REMAINING)}] DONE {mol_id}: {res.get('verdict')} | RMSD={res.get('rmsd_mean_A')}±{res.get('rmsd_std_A')} A | last1ns={res.get('rmsd_last1ns_mean_A')} A | contacts={res.get('contact_persistence_pct')}% | {res.get('ns_per_day')} ns/day",
            flush=True,
        )
    except Exception as exc:
        errors[mol_id] = f"{type(exc).__name__}: {exc}"
        print(f"[{idx}/{len(REMAINING)}] ERROR {mol_id}: {errors[mol_id]}", flush=True)
        traceback.print_exc()

    summary = {
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
        "completed": list(all_done.values()),
        "errors": errors,
    }
    (RESULTS_DIR / "level3c_colab_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with tarfile.open("/content/level3c_colab_results.tar.gz", "w:gz") as tf:
        for p in sorted(RESULTS_DIR.glob("*.json")):
            tf.add(p, arcname=p.name)

print("\\n=== Colab Level-3C Remaining Batch Complete ===", flush=True)
'''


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


def main() -> None:
    _run(["nvidia-smi"])
    bundle = Path("/content/level3c_colab_bundle.tar.gz")
    if not bundle.exists():
        raise FileNotFoundError(f"Missing bundle: {bundle}")
    OAD_ROOT.mkdir(parents=True, exist_ok=True)
    with tarfile.open(bundle, "r:gz") as tf:
        tf.extractall(OAD_ROOT, filter="data")
    print(f"Extracted bundle into {OAD_ROOT}", flush=True)

    if not MD_PYTHON.exists():
        uv_bin = shutil.which("uv")
        py312 = shutil.which("python3.12")
        if not uv_bin or not py312:
            raise RuntimeError(f"Missing uv ({uv_bin}) or python3.12 ({py312})")
        _run([uv_bin, "venv", "--python", py312, "/content/md_venv"])
    _run([
        shutil.which("uv") or "uv",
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

    _run([
        str(MD_PYTHON),
        "-c",
        "import openmm, sys; sys.path.insert(0, '/content/oad/tools'); from gpu_md_explicit_water import run_explicit_water_md; plats=[openmm.Platform.getPlatform(i).getName() for i in range(openmm.Platform.getNumPlatforms())]; print('OPENMM_PLATS:', plats, 'IMPORT_OK'); assert any(p in plats for p in ('CUDA','OpenCL'))",
    ])
    WORKER_SCRIPT.write_text(WORKER_CODE, encoding="utf-8")
    _run([str(MD_PYTHON), "-u", str(WORKER_SCRIPT)], cwd=OAD_ROOT)


if __name__ == "__main__":
    main()

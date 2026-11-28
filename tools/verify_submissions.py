"""Deterministic CI verifier for multi-machine OpenAgingDock candidate submissions."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from verify_candidate import verify_candidate


def _verify_one(args_tuple: tuple[str, int, int]) -> dict:
    sp_str, exhaustiveness, timeout_s = args_tuple
    sp = Path(sp_str)
    if not sp.exists():
        return {"file": sp_str, "passed": False, "error": "missing_file"}
    sub = json.loads(sp.read_text(encoding="utf-8"))
    res = verify_candidate(
        target_id=sub["target_id"],
        smiles=sub["smiles"],
        name=sub.get("name", ""),
        source_id=sub.get("mol_id", ""),
        exhaustiveness=exhaustiveness,
        save_pose=None,
        timeout_s=timeout_s,
    )
    claimed = float(sub["consensus_kcal"])
    recomputed = float(res.get("consensus_kcal", 0.0))
    delta = abs(recomputed - claimed)
    passed = res["verdict"].startswith("PASS_") and delta <= 0.35
    return {
        "file": str(sp),
        "target_id": sub["target_id"],
        "mol_id": sub.get("mol_id"),
        "name": sub.get("name"),
        "node_name": sub.get("node_name"),
        "verdict": res["verdict"],
        "claimed_kcal": claimed,
        "recomputed_kcal": recomputed,
        "delta_kcal": round(delta, 3),
        "passed": passed,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify one or more OpenAgingDock submission JSON files.")
    parser.add_argument("files", nargs="*", help="Submission JSON paths (default: all submissions/*.json)")
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 2))
    args = parser.parse_args()

    if args.files:
        sub_paths = [Path(p) for p in args.files]
    else:
        sub_dir = ROOT_DIR / "submissions"
        sub_paths = sorted(sub_dir.glob("*.json")) if sub_dir.exists() else []

    if not sub_paths:
        print("[verify_submissions] No submission files to verify.")
        return

    all_ok = True
    report = []
    tasks = [(str(sp), args.exhaustiveness, args.timeout) for sp in sub_paths]
    if args.workers <= 1 or len(tasks) <= 1:
        for t in tasks:
            r = _verify_one(t)
            if not r.get("passed"):
                all_ok = False
            report.append(r)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            for fut in as_completed([executor.submit(_verify_one, t) for t in tasks]):
                r = fut.result()
                if not r.get("passed"):
                    all_ok = False
                report.append(r)

    report.sort(key=lambda r: r.get("file", ""))
    print(json.dumps(report, indent=2))
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

"""Deterministic CI verifier for multi-machine OpenAgingDock candidate submissions."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from verify_candidate import verify_candidate


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify one or more OpenAgingDock submission JSON files.")
    parser.add_argument("files", nargs="*", help="Submission JSON paths (default: all submissions/*.json)")
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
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
    for sp in sub_paths:
        if not sp.exists():
            print(f"[verify_submissions] Missing file: {sp}", file=sys.stderr)
            all_ok = False
            continue
        sub = json.loads(sp.read_text(encoding="utf-8"))
        res = verify_candidate(
            target_id=sub["target_id"],
            smiles=sub["smiles"],
            name=sub.get("name", ""),
            source_id=sub.get("mol_id", ""),
            exhaustiveness=args.exhaustiveness,
            save_pose=None,
            timeout_s=args.timeout,
        )
        claimed = float(sub["consensus_kcal"])
        recomputed = float(res.get("consensus_kcal", 0.0))
        delta = abs(recomputed - claimed)
        passed = res["verdict"].startswith("PASS_") and delta <= 0.35
        if not passed:
            all_ok = False
        report.append({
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
        })

    print(json.dumps(report, indent=2))
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

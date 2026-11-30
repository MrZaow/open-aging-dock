"""Batch runner for Level-3C 5 ns Explicit-Water TIP3P GPU MD on 15-PGDH finalists."""

from __future__ import annotations

import argparse
import json
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from gpu_md_explicit_water import RESULTS_DIR, run_explicit_water_md  # noqa: E402

CANDIDATES = [
    {
        "mol_id": "SW033291",
        "name": "SW033291 (Positive Control, IC50=1.5nM)",
        "smiles": "CCCCS(=O)C1=C(C2=C(S1)N=C(C=C2C3=CC=CC=C3)C4=CC=CS4)N",
    },
    {
        "mol_id": "AI_PERI_08_COO",
        "name": "AI_PERI_08 (-COO- pH 7.4)",
        "smiles": "O=C([O-])c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1",
    },
    {
        "mol_id": "BROAD_01797",
        "name": "filgotinib",
        "smiles": "O=C(Nc1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1)C1CC1",
    },
    {
        "mol_id": "BROAD_02565",
        "name": "losmapimod",
        "smiles": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
    },
    {
        "mol_id": "AI_PERI_07",
        "name": "AI_PERI_07 (-CONH2)",
        "smiles": "NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1",
    },
]


def _write_summary(
    summary_path: Path,
    results_by_id: dict[str, dict],
    errors_by_id: dict[str, str],
    ns: float,
) -> None:
    completed = sorted(
        results_by_id.values(),
        key=lambda r: float(r.get("rmsd_mean_A", 999.0)),
    )
    pending = [
        c["mol_id"]
        for c in CANDIDATES
        if c["mol_id"] not in results_by_id and c["mol_id"] not in errors_by_id
    ]
    payload = {
        "target": "15pgdh",
        "ns": ns,
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
        "completed_count": len(completed),
        "total_count": len(CANDIDATES),
        "completed": completed,
        "errors": errors_by_id,
        "pending": pending,
    }
    summary_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Level-3C 5 ns explicit-water MD batch.")
    parser.add_argument("--ns", type=float, default=5.0)
    parser.add_argument("--resume", action="store_true", help="Skip completed runs with prod_ps >= target.")
    parser.add_argument("--platform", default="auto")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    summary_path = RESULTS_DIR / "level3c_5ns_summary.json"
    results_by_id: dict[str, dict] = {}
    errors_by_id: dict[str, str] = {}

    target_ps = float(args.ns) * 1000.0 - 1.0
    print(f"=== Level-3C Explicit Water Batch ({args.ns} ns, platform={args.platform}, resume={args.resume}) ===", flush=True)

    for idx, cand in enumerate(CANDIDATES, start=1):
        mol_id = cand["mol_id"]
        out_file = RESULTS_DIR / f"md_explicit_5ns_{mol_id}.json"

        if args.resume and out_file.exists():
            try:
                existing = json.loads(out_file.read_text(encoding="utf-8"))
                if float(existing.get("prod_ps", 0.0)) >= target_ps:
                    print(f"[{idx}/{len(CANDIDATES)}] SKIP {mol_id} (already done: {existing.get('prod_ps')} ps, RMSD={existing.get('rmsd_mean_A')} A)", flush=True)
                    results_by_id[mol_id] = existing
                    _write_summary(summary_path, results_by_id, errors_by_id, args.ns)
                    continue
            except Exception:
                pass

        print(f"[{idx}/{len(CANDIDATES)}] START 15pgdh_{mol_id} ({cand['name']}) for {args.ns} ns...", flush=True)
        try:
            res = run_explicit_water_md(
                target_id="15pgdh",
                mol_id=mol_id,
                smiles=cand["smiles"],
                name=cand["name"],
                ns=args.ns,
                platform_pref=args.platform,
            )
            out_file.write_text(json.dumps(res, indent=2), encoding="utf-8")
            results_by_id[mol_id] = res
            print(
                f"[{idx}/{len(CANDIDATES)}] DONE {mol_id}: {res.get('verdict')} | RMSD={res.get('rmsd_mean_A')}±{res.get('rmsd_std_A')} A | last1ns={res.get('rmsd_last1ns_mean_A')} A | contacts={res.get('contact_persistence_pct')}% | {res.get('ns_per_day')} ns/day",
                flush=True,
            )
        except Exception as exc:
            err_msg = f"{type(exc).__name__}: {exc}"
            errors_by_id[mol_id] = err_msg
            print(f"[{idx}/{len(CANDIDATES)}] ERROR {mol_id}: {err_msg}", flush=True)
            traceback.print_exc()

        _write_summary(summary_path, results_by_id, errors_by_id, args.ns)

    print("=== Level-3C Batch Complete ===", flush=True)


if __name__ == "__main__":
    main()

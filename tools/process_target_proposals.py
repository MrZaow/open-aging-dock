"""Deterministic CI gatekeeper for peer-reviewed AI target proposals (AUROC >= 0.70)."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from build_site import build_site
from desk_client import fetch_rejected_targets, fetch_target_proposals, get_desk_config
from prepare_targets import DYNAMIC_SPECS_PATH, TARGETS_DIR

_SLUG_RE = re.compile(r"^[a-z0-9]{2,20}$")


def _service_headers(upsert: bool = False) -> dict[str, str] | None:
    service_key = os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()
    if not service_key:
        return None
    headers = {
        "apikey": service_key,
        "Content-Type": "application/json",
    }
    if service_key.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {service_key}"
    if upsert:
        headers["Prefer"] = "resolution=merge-duplicates"
    return headers


def _patch_proposal(proposal_id: str, body: dict[str, Any]) -> bool:
    headers = _service_headers(upsert=False)
    url, _ = get_desk_config()
    if not headers or not url or not proposal_id:
        return False
    try:
        resp = requests.patch(
            f"{url}/rest/v1/oad_target_proposals",
            params={"proposal_id": f"eq.{proposal_id}"},
            headers=headers,
            json=body,
            timeout=10,
        )
        return 200 <= resp.status_code < 300
    except Exception:
        return False


def _upsert_table(table: str, row: dict[str, Any]) -> bool:
    headers = _service_headers(upsert=True)
    url, _ = get_desk_config()
    if not headers or not url:
        return False
    try:
        resp = requests.post(
            f"{url}/rest/v1/{table}",
            headers=headers,
            json=row,
            timeout=10,
        )
        return 200 <= resp.status_code < 300
    except Exception:
        return False


def _restore_dynamic_specs(had_file: bool, previous_text: str) -> None:
    if had_file:
        DYNAMIC_SPECS_PATH.write_text(previous_text, encoding="utf-8")
    else:
        DYNAMIC_SPECS_PATH.unlink(missing_ok=True)


def _process_one_proposal(
    prop: dict[str, Any],
    rejected_ids: set[str],
    rejected_uniprots: set[str],
    workers: int,
    max_actives: int,
) -> dict[str, Any]:
    pid = str(prop.get("proposal_id") or "")
    tid = str(prop.get("target_id") or "").strip().lower()
    uniprot = str(prop.get("uniprot") or "").strip().upper()
    chembl_id = str(prop.get("chembl_target_id") or "").strip().upper()

    if int(prop.get("approvals_count") or 0) < 2 or int(prop.get("rejections_count") or 0) >= 2:
        return {"proposal_id": pid, "target_id": tid, "outcome": "skipped", "reason": "insufficient_peer_approvals"}
    if not _SLUG_RE.match(tid):
        return {"proposal_id": pid, "target_id": tid, "outcome": "failed", "reason": "invalid_target_slug"}
    if (TARGETS_DIR / tid / "target.json").exists():
        _patch_proposal(pid, {"status": "benchmark_failed", "ci_note": "Target already exists in repo"})
        return {"proposal_id": pid, "target_id": tid, "outcome": "failed", "reason": "already_in_repo"}
    if tid in rejected_ids or uniprot in rejected_uniprots:
        _patch_proposal(pid, {"status": "benchmark_failed", "ci_note": "Target matches blacklisted target"})
        return {"proposal_id": pid, "target_id": tid, "outcome": "failed", "reason": "blacklisted"}

    had_dyn = DYNAMIC_SPECS_PATH.exists()
    prev_dyn_text = DYNAMIC_SPECS_PATH.read_text(encoding="utf-8") if had_dyn else ""
    try:
        dyn = json.loads(prev_dyn_text) if prev_dyn_text.strip() else {}
        if not isinstance(dyn, dict):
            dyn = {}
    except Exception:
        dyn = {}

    dyn[tid] = {
        "name": str(prop.get("name") or tid),
        "gene": str(prop.get("gene") or tid.upper()),
        "pillar": str(prop.get("pillar") or "Longevity"),
        "uniprot": uniprot,
        "chembl_target_id": chembl_id,
        "aging_rationale": str(prop.get("aging_rationale") or ""),
        "box_size": float(prop.get("box_size") or 22.0),
        "conformations": list(prop.get("conformations") or []),
    }
    TARGETS_DIR.mkdir(parents=True, exist_ok=True)
    DYNAMIC_SPECS_PATH.write_text(json.dumps(dyn, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    auroc: float | None = None
    fail_reason = ""
    try:
        subprocess.run(
            [sys.executable, str(ROOT_DIR / "src" / "prepare_targets.py"), "--targets", tid],
            cwd=str(ROOT_DIR),
            check=True,
            timeout=1200,
        )
        subprocess.run(
            [
                sys.executable,
                str(ROOT_DIR / "src" / "benchmark_target.py"),
                "--targets",
                tid,
                "--workers",
                str(max(1, workers)),
                "--max-actives",
                str(max(10, max_actives)),
            ],
            cwd=str(ROOT_DIR),
            check=True,
            timeout=1200,
        )
        bench_path = TARGETS_DIR / tid / "benchmark.json"
        if not bench_path.exists():
            raise RuntimeError("benchmark.json missing after benchmark_target.py")
        bench = json.loads(bench_path.read_text(encoding="utf-8"))
        auroc = float(bench.get("auroc_ensemble_mean") or 0.0)
        ef10 = float(bench.get("ef10") or 0.0)
        n_act = int(bench.get("n_actives_docked") or 0)
        n_dec = int(bench.get("n_decoys_docked") or 0)
        passed = bool(bench.get("benchmark_passed")) and n_act >= 10 and n_dec >= 20
        if not passed:
            fail_reason = (
                f"BENCHMARK_FAILED: AUROC={auroc:.4f}, p={bench.get('mann_whitney_p')}, "
                f"actives={n_act}, decoys={n_dec}"
            )
    except Exception as exc:
        fail_reason = f"CI_EXECUTION_ERROR: {exc}"[:400]

    if not fail_reason:
        note = f"Auto-validated CI target (AUROC {auroc:.4f}, EF10 {ef10:.2f}x)"
        _upsert_table(
            "oad_target_policy",
            {
                "target_id": tid,
                "enabled": True,
                "gpu_enabled": False,
                "priority": 35,
                "docked_cap": 20000,
                "note": note,
            },
        )
        _patch_proposal(
            pid,
            {
                "status": "benchmark_passed",
                "ci_auroc": auroc,
                "ci_note": note,
            },
        )
        return {
            "proposal_id": pid,
            "target_id": tid,
            "outcome": "passed",
            "auroc": auroc,
            "ef10": ef10,
        }

    # Rollback files cleanly on failure
    shutil.rmtree(TARGETS_DIR / tid, ignore_errors=True)
    _restore_dynamic_specs(had_dyn, prev_dyn_text)
    _patch_proposal(
        pid,
        {
            "status": "benchmark_failed",
            "ci_auroc": auroc,
            "ci_note": fail_reason,
        },
    )
    _upsert_table(
        "oad_rejected_targets",
        {
            "target_id": tid,
            "uniprot": uniprot,
            "chembl_target_id": chembl_id,
            "reason": fail_reason,
            "auroc": auroc,
        },
    )
    return {
        "proposal_id": pid,
        "target_id": tid,
        "outcome": "failed",
        "auroc": auroc,
        "reason": fail_reason,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark approved AI target proposals deterministically.")
    parser.add_argument("--max-proposals", type=int, default=1)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--max-actives", type=int, default=20)
    parser.add_argument("--dry-run", action="store_true", help="List approved proposals without running docking.")
    args = parser.parse_args()

    approved = fetch_target_proposals(statuses=["approved_for_ci"], limit=max(1, args.max_proposals))
    rejected_rows = fetch_rejected_targets()
    rejected_ids = {str(r.get("target_id") or "").lower() for r in rejected_rows}
    rejected_uniprots = {str(r.get("uniprot") or "").upper() for r in rejected_rows if r.get("uniprot")}

    if args.dry_run:
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "approved_for_ci": len(approved),
                    "proposals": [
                        {
                            "proposal_id": p.get("proposal_id"),
                            "target_id": p.get("target_id"),
                            "approvals_count": p.get("approvals_count"),
                        }
                        for p in approved
                    ],
                    "blacklisted_count": len(rejected_rows),
                },
                indent=2,
            )
        )
        return

    details: list[dict[str, Any]] = []
    passed = 0
    failed = 0
    for prop in approved[: max(1, args.max_proposals)]:
        res = _process_one_proposal(
            prop=prop,
            rejected_ids=rejected_ids,
            rejected_uniprots=rejected_uniprots,
            workers=args.workers,
            max_actives=args.max_actives,
        )
        details.append(res)
        if res.get("outcome") == "passed":
            passed += 1
        elif res.get("outcome") == "failed":
            failed += 1

    if passed > 0:
        build_site()

    print(
        json.dumps(
            {
                "processed": len(details),
                "passed": passed,
                "failed": failed,
                "details": details,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

"""Fetch anonymous Desk submissions, GPU MD runs, and AI audits, verify, and merge into the repo."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from build_site import build_site
from desk_client import (
    fetch_pending_audits,
    fetch_pending_gpu_md,
    fetch_pending_submissions,
    get_desk_config,
)
from verify_candidate import verify_candidate

SUBMISSIONS_DIR = ROOT_DIR / "submissions"
POSES_DIR = ROOT_DIR / "docs" / "poses"
STATE_DIR = ROOT_DIR / "state"
DOSSIERS_DIR = ROOT_DIR / "dossiers"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"
AUDITED_PATH = STATE_DIR / "audited.json"


def _mark_ci_verified(submission_id: str) -> None:
    """Optionally mark a submission verified in Supabase if a service key is provided."""
    service_key = os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()
    if not service_key:
        return
    url, _ = get_desk_config()
    if not url:
        return
    try:
        requests.patch(
            f"{url}/rest/v1/oad_submissions",
            params={"submission_id": f"eq.{submission_id}"},
            headers={
                "apikey": service_key,
                "Authorization": f"Bearer {service_key}",
                "Content-Type": "application/json",
            },
            json={"ci_verified": True},
            timeout=8,
        )
    except Exception:
        pass


def _verify_single_desk_row(task: tuple[dict, int, int]) -> dict:
    """Worker-safe deterministic verification of a single pending Desk candidate."""
    row, exhaustiveness, timeout_s = task
    sub_id = str(row.get("submission_id") or "").strip()
    target_id = str(row.get("target_id") or "").strip()
    mol_id = str(row.get("mol_id") or "").strip()
    smiles = str(row.get("smiles") or "").strip()
    if not sub_id or not target_id or not smiles:
        return {"ok": False, "sub_id": sub_id}

    pose_path = POSES_DIR / f"{sub_id}.pdbqt"
    res = verify_candidate(
        target_id=target_id,
        smiles=smiles,
        name=str(row.get("name") or sub_id),
        source_id=mol_id,
        exhaustiveness=exhaustiveness,
        save_pose=pose_path,
        timeout_s=timeout_s,
    )
    if res.get("verdict") != "PASS_PEARL":
        if pose_path.exists():
            pose_path.unlink(missing_ok=True)
        return {"ok": False, "sub_id": sub_id, "verdict": res.get("verdict")}

    claimed = row.get("consensus_kcal")
    recomputed = float(res["consensus_kcal"])
    if claimed is not None and abs(recomputed - float(claimed)) > 0.75:
        if pose_path.exists():
            pose_path.unlink(missing_ok=True)
        return {"ok": False, "sub_id": sub_id, "verdict": "FAIL_DELTA_MISMATCH"}

    confs = res.get("conformations", [])
    prof = res.get("profile") or {}
    payload = {
        "submission_id": sub_id,
        "target_id": target_id,
        "mol_id": mol_id,
        "name": row.get("name") or sub_id,
        "smiles": smiles,
        "source": row.get("source") or "Desk",
        "clinical_phase": row.get("clinical_phase") or "-",
        "node_name": row.get("node_name") or "community-node",
        "verdict": res["verdict"],
        "consensus_kcal": recomputed,
        "conf1_kcal": confs[0]["affinity_kcal"] if len(confs) >= 1 else None,
        "conf2_kcal": confs[1]["affinity_kcal"] if len(confs) >= 2 else None,
        "max_tanimoto": res.get("max_tanimoto"),
        "qed": prof.get("qed", row.get("qed")),
        "n_pocket_contacts": res.get("min_pocket_contacts"),
        "n_polar_contacts": res.get("min_polar_contacts"),
        "contacted_residues": ", ".join((res.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10]),
        "pose_pdbqt": pose_path.read_text(encoding="utf-8", errors="replace") if pose_path.exists() else "",
        "created_at_utc": row.get("created_at") or datetime.now(timezone.utc).isoformat(),
    }
    return {"ok": True, "sub_id": sub_id, "payload": payload}


def _merge_pending_gpu_md(known_ids: set[str]) -> int:
    """Merge anonymous Desk GPU MD validations into state/gpu_md_results.json."""
    rows = fetch_pending_gpu_md(limit=100, exclude_ids=[])
    if not rows:
        return 0
    existing: dict[str, dict] = {}
    if GPU_MD_PATH.exists():
        try:
            existing = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    merged_count = 0
    for r in rows:
        gid = str(r.get("id") or "").strip()
        if not gid or gid not in known_ids:
            continue
        verdict = str(r.get("verdict") or "")
        if verdict not in ("STABLE_BINDER", "MARGINAL_BINDER", "UNSTABLE_EJECTED"):
            continue
        rep_new = int(r.get("replicates") or 1)
        dur_new = float(r.get("duration_ps") or 50.0)
        budget_new = rep_new * dur_new
        cur = existing.get(gid)
        if cur:
            budget_cur = int(cur.get("replicates") or 1) * float(cur.get("duration_ps") or 0.0)
            if budget_new <= budget_cur:
                continue
        existing[gid] = {
            k: v for k, v in r.items() if k not in ("merged",) and v is not None
        }
        merged_count += 1

    if merged_count > 0:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        GPU_MD_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    return merged_count


_AUDIT_EVIDENCE_RE = re.compile(
    r"(CHEMBL\d+|PMID|PubMed|10\.\d{4,9}/|\b\d+(?:\.\d+)?\s*(?:nM|µM|uM|kcal/mol)\b|IC50|EC50|\bKi\b|\bKd\b|UniProt)",
    re.IGNORECASE,
)


def _load_known_pearl_ids() -> set[str]:
    """Collect every verified pearl ID across submissions/ and docs/data.json."""
    ids = {p.stem for p in SUBMISSIONS_DIR.glob("*.json")}
    data_path = ROOT_DIR / "docs" / "data.json"
    if data_path.exists():
        try:
            payload = json.loads(data_path.read_text(encoding="utf-8"))
            for t in payload.get("targets", []):
                for p in t.get("pearls", []):
                    pid = str(p.get("id") or "").strip()
                    if pid:
                        ids.add(pid)
        except Exception:
            pass
    return ids


def _merge_pending_audits(known_ids: set[str]) -> int:
    """Merge anonymous Desk AI audits into dossiers/ and state/audited.json."""
    existing: dict[str, dict] = {}
    if AUDITED_PATH.exists():
        try:
            existing = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    rows = fetch_pending_audits(limit=50, exclude_ids=list(existing.keys()))
    if not rows:
        return 0

    DOSSIERS_DIR.mkdir(parents=True, exist_ok=True)
    merged_count = 0
    per_node_counts: dict[str, int] = {}
    for r in rows:
        aid = str(r.get("id") or "").strip()
        verdict = str(r.get("verdict") or "").strip()
        reason = str(r.get("one_line_reason") or "").strip()
        dossier_md = str(r.get("dossier_md") or "")
        node_name = str(r.get("node_name") or "agent-node").strip() or "agent-node"
        if (
            not aid
            or aid not in known_ids
            or aid in existing
            or verdict not in ("PROMISING_NOVEL", "UNCERTAIN_NEEDS_DATA", "REJECTED_CLINICAL_SAFETY")
            or len(reason) < 10
            or len(dossier_md) < 200
            or not _AUDIT_EVIDENCE_RE.search(dossier_md)
        ):
            continue
        if per_node_counts.get(node_name, 0) >= 50:
            continue
        per_node_counts[node_name] = per_node_counts.get(node_name, 0) + 1
        dossier_rel = f"dossiers/{aid}.md"
        (ROOT_DIR / dossier_rel).write_text(dossier_md, encoding="utf-8")
        entry = {
            "verdict": verdict,
            "one_line_reason": reason[:400],
            "dossier_path": dossier_rel,
            "audited_at_utc": str(r.get("audited_at_utc") or datetime.now(timezone.utc).isoformat()),
            "audited_by": node_name,
        }
        if r.get("agent_tool"):
            entry["agent_tool"] = str(r["agent_tool"])[:48]
        if r.get("model"):
            entry["model"] = str(r["model"])[:64]
        existing[aid] = entry
        merged_count += 1

    if merged_count > 0:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        AUDITED_PATH.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    return merged_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify pending Supabase Desk submissions deterministically.")
    parser.add_argument("--limit", type=int, default=40)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--dry-run", action="store_true", help="List pending items without verifying or writing files.")
    parser.add_argument("--force-build", action="store_true", help="Rebuild docs even if no new Desk rows were merged.")
    args = parser.parse_args()

    SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    existing_ids = [p.stem for p in SUBMISSIONS_DIR.glob("*.json")]
    pending = fetch_pending_submissions(limit=args.limit, exclude_ids=existing_ids)

    if args.dry_run:
        pending_gpu = fetch_pending_gpu_md(limit=50, exclude_ids=[])
        existing_aud = list(json.loads(AUDITED_PATH.read_text(encoding="utf-8")).keys()) if AUDITED_PATH.exists() else []
        pending_aud = fetch_pending_audits(limit=20, exclude_ids=existing_aud)
        summary = {
            "dry_run": True,
            "existing_local": len(existing_ids),
            "pending_submissions": len(pending),
            "pending_gpu_md": len(pending_gpu),
            "pending_audits": len(pending_aud),
        }
        print(json.dumps(summary, indent=2))
        return

    accepted = 0
    rejected = 0
    rejected_offtarget = 0
    written_files: list[str] = []

    if pending:
        tasks = [(row, args.exhaustiveness, args.timeout) for row in pending]
        with ProcessPoolExecutor(max_workers=max(1, args.workers)) as pool:
            for fut in as_completed([pool.submit(_verify_single_desk_row, t) for t in tasks]):
                res = fut.result()
                if not res.get("ok"):
                    rejected += 1
                    if res.get("verdict") == "FAIL_KNOWN_OFFTARGET":
                        rejected_offtarget += 1
                    continue
                sub_id = res["sub_id"]
                out_path = SUBMISSIONS_DIR / f"{sub_id}.json"
                out_path.write_text(json.dumps(res["payload"], indent=2), encoding="utf-8")
                _mark_ci_verified(sub_id)
                accepted += 1
                written_files.append(str(out_path.relative_to(ROOT_DIR)))

    known_ids = _load_known_pearl_ids()
    gpu_merged = _merge_pending_gpu_md(known_ids)
    audits_merged = _merge_pending_audits(known_ids)

    if accepted > 0 or gpu_merged > 0 or audits_merged > 0 or args.force_build:
        build_site()

    print(
        json.dumps(
            {
                "checked": len(pending),
                "accepted": accepted,
                "rejected": rejected,
                "rejected_offtarget": rejected_offtarget,
                "gpu_md_merged": gpu_merged,
                "audits_merged": audits_merged,
                "written_files": written_files,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

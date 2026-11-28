"""Fetch anonymous PASS_PEARL submissions from Supabase Desk, re-verify deterministically, and write to submissions/."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from desk_client import fetch_pending_submissions, get_desk_config
from verify_candidate import verify_candidate

SUBMISSIONS_DIR = ROOT_DIR / "submissions"
POSES_DIR = ROOT_DIR / "docs" / "poses"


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


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify pending Supabase Desk submissions deterministically.")
    parser.add_argument("--limit", type=int, default=15)
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--dry-run", action="store_true", help="List pending submissions without verifying or writing files.")
    args = parser.parse_args()

    SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    existing_ids = [p.stem for p in SUBMISSIONS_DIR.glob("*.json")]
    pending = fetch_pending_submissions(limit=args.limit, exclude_ids=existing_ids)

    if args.dry_run:
        summary = {
            "dry_run": True,
            "existing_local": len(existing_ids),
            "pending_count": len(pending),
            "pending_ids": [p.get("submission_id") for p in pending],
        }
        print(json.dumps(summary, indent=2))
        return

    accepted = 0
    rejected = 0
    written_files: list[str] = []

    for row in pending:
        sub_id = str(row.get("submission_id") or "").strip()
        target_id = str(row.get("target_id") or "").strip()
        mol_id = str(row.get("mol_id") or "").strip()
        smiles = str(row.get("smiles") or "").strip()
        if not sub_id or not target_id or not smiles:
            rejected += 1
            continue

        pose_path = POSES_DIR / f"{sub_id}.pdbqt"
        res = verify_candidate(
            target_id=target_id,
            smiles=smiles,
            name=str(row.get("name") or sub_id),
            source_id=mol_id,
            exhaustiveness=args.exhaustiveness,
            save_pose=pose_path,
            timeout_s=args.timeout,
        )

        if res.get("verdict") != "PASS_PEARL":
            rejected += 1
            if pose_path.exists():
                pose_path.unlink(missing_ok=True)
            continue

        claimed = row.get("consensus_kcal")
        recomputed = float(res["consensus_kcal"])
        if claimed is not None and abs(recomputed - float(claimed)) > 0.35:
            rejected += 1
            if pose_path.exists():
                pose_path.unlink(missing_ok=True)
            continue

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
        out_path = SUBMISSIONS_DIR / f"{sub_id}.json"
        out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        _mark_ci_verified(sub_id)
        accepted += 1
        written_files.append(str(out_path.relative_to(ROOT_DIR)))

    print(
        json.dumps(
            {
                "checked": len(pending),
                "accepted": accepted,
                "rejected": rejected,
                "written_files": written_files,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

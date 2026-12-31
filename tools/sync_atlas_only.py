"""Fast, lightweight 100% Atlas AI sync (zero RDKit, zero Vina, zero 3D re-docking)."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from build_site import build_site
from desk_client import fetch_pending_task_reports, get_desk_config
from ingest_supplements import (
    ingest_atlas_expansions,
    ingest_evidence_refreshes,
    ingest_interaction_reports,
    ingest_supplement_reports,
)

STATE_DIR = ROOT_DIR / "state"
REPORTS_DIR = ROOT_DIR / "dossiers" / "reports"
ATLAS_TYPES = {
    "supplement_evidence_audit",
    "supplement_red_team",
    "generics_evidence_audit",
    "generics_red_team",
    "atlas_expansion",
    "interaction_evidence_audit",
    "evidence_refresh",
}
ATLAS_PREFIXES = (
    "supplement_",
    "generics_",
    "atlas_expansion",
    "interaction_",
    "evidence_refresh",
)


def _mark_merged(report_id: str) -> bool:
    service_key = os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()
    if not service_key or not report_id:
        return False
    url, _ = get_desk_config()
    if not url:
        return False
    headers = {
        "apikey": service_key,
        "Content-Type": "application/json",
    }
    if service_key.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {service_key}"
    try:
        resp = requests.patch(
            f"{url}/rest/v1/oad_task_reports",
            params={"report_id": f"eq.{report_id}"},
            headers=headers,
            json={"merged": True},
            timeout=10,
        )
        return 200 <= resp.status_code < 300
    except Exception as exc:
        print(f"[atlas_sync] patch failed for {report_id}: {exc}", file=sys.stderr)
        return False


def _save_pending_atlas_reports(limit: int = 500) -> int:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    existing_ids = [
        p.stem
        for p in REPORTS_DIR.glob("*.md")
        if p.stem.startswith(ATLAS_PREFIXES)
    ]
    saved = 0
    while saved < limit:
        batch_lim = min(100, limit - saved)
        rows = fetch_pending_task_reports(limit=batch_lim, exclude_ids=existing_ids)
        if not rows:
            break
        batch_progressed = 0
        for r in rows:
            rid_raw = str(r.get("report_id") or "").strip()
            ttype = str(r.get("task_type") or "").strip().lower()
            if ttype not in ATLAS_TYPES:
                if rid_raw and rid_raw not in existing_ids:
                    existing_ids.append(rid_raw)
                continue
            rid = re.sub(r"[^A-Za-z0-9_.-]+", "_", rid_raw)
            md = str(r.get("report_md") or "")
            summary = str(r.get("summary") or "").strip()
            if not rid or len(md) < 200 or len(summary) < 15:
                if rid_raw and rid_raw not in existing_ids:
                    existing_ids.append(rid_raw)
                continue
            out_path = REPORTS_DIR / f"{rid}.md"
            if not out_path.exists():
                header = (
                    f"<!-- task_key={r.get('task_key','')} | type={ttype} "
                    f"| verdict={r.get('verdict','')} | by={r.get('node_name','')} ({r.get('model','')}) -->\n\n"
                )
                out_path.write_text(header + md, encoding="utf-8")
                saved += 1
                batch_progressed += 1
            if rid not in existing_ids:
                existing_ids.append(rid)
            _mark_merged(rid_raw)
        if batch_progressed == 0 and len(rows) < batch_lim:
            break
    return saved


def main() -> None:
    ap = argparse.ArgumentParser(description="Fast Atlas-only AI report sync")
    ap.add_argument("--limit", type=int, default=500)
    ap.add_argument("--force-build", action="store_true")
    args = ap.parse_args()

    reports_saved = _save_pending_atlas_reports(limit=max(1, min(args.limit, 1000)))

    processed_p = STATE_DIR / "supplements_processed_reports.json"
    expansion_ingest = ingest_atlas_expansions(
        REPORTS_DIR,
        STATE_DIR / "supplements_atlas.json",
        STATE_DIR / "supplements_backlog.json",
        STATE_DIR / "supplements_pending_redteam.json",
        STATE_DIR / "generics_atlas.json",
        STATE_DIR / "generics_backlog.json",
        STATE_DIR / "generics_pending_redteam.json",
        processed_p,
    )
    supp_ingest = ingest_supplement_reports(
        REPORTS_DIR,
        STATE_DIR / "supplements_atlas.json",
        STATE_DIR / "supplements_backlog.json",
        STATE_DIR / "supplements_pending_redteam.json",
        processed_p,
    )
    gen_ingest = ingest_supplement_reports(
        REPORTS_DIR,
        STATE_DIR / "generics_atlas.json",
        STATE_DIR / "generics_backlog.json",
        STATE_DIR / "generics_pending_redteam.json",
        processed_p,
        audit_types=("generics_evidence_audit", "generics_audit"),
        redteam_types=("generics_red_team",),
        is_rx=True,
    )
    interaction_ingest = ingest_interaction_reports(
        REPORTS_DIR,
        STATE_DIR / "interactions_atlas.json",
        STATE_DIR / "interactions_backlog.json",
        processed_p,
    )
    refresh_otc_ingest = ingest_evidence_refreshes(
        REPORTS_DIR,
        STATE_DIR / "supplements_atlas.json",
        processed_p,
        target_scope="otc",
    )
    refresh_rx_ingest = ingest_evidence_refreshes(
        REPORTS_DIR,
        STATE_DIR / "generics_atlas.json",
        processed_p,
        target_scope="rx",
    )

    rebuilt = False
    if (
        reports_saved > 0
        or expansion_ingest.get("changed", 0) > 0
        or supp_ingest.get("changed", 0) > 0
        or gen_ingest.get("changed", 0) > 0
        or interaction_ingest.get("changed", 0) > 0
        or refresh_otc_ingest.get("changed", 0) > 0
        or refresh_rx_ingest.get("changed", 0) > 0
        or args.force_build
    ):
        build_site()
        rebuilt = True

    print(
        json.dumps(
            {
                "reports_saved": reports_saved,
                "expansions_ingested": expansion_ingest,
                "supplements_ingested": supp_ingest,
                "generics_ingested": gen_ingest,
                "interactions_ingested": interaction_ingest,
                "refresh_otc_ingested": refresh_otc_ingest,
                "refresh_rx_ingested": refresh_rx_ingest,
                "rebuilt": rebuilt,
                "supabase_service_key_configured": bool(
                    os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

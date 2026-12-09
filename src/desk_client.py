"""Lightweight client for the OpenAgingDock Supabase Desk (live nodes, shard leases, anonymous submissions)."""

from __future__ import annotations

import argparse
import json
import os
import platform
import socket
import sys
import uuid
from pathlib import Path
from typing import Any

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_STATE_DIR = ROOT_DIR / "state"

DEFAULT_SUPABASE_URL = "https://rvqgaonrtfehgjzodpzc.supabase.co"
DEFAULT_SUPABASE_KEY = "sb_publishable_EikSBhBFGYwrd-xx7wzlKQ_DuoDEoNn"


def desk_enabled() -> bool:
    """Return False when OAD_OFFLINE=1 or URL/key are explicitly cleared."""
    if os.environ.get("OAD_OFFLINE", "").strip() in ("1", "true", "TRUE", "yes"):
        return False
    url, key = get_desk_config()
    return bool(url and key)


def get_desk_config() -> tuple[str, str]:
    """Resolve Supabase Desk URL and publishable key with env overrides."""
    url = os.environ.get("OAD_SUPABASE_URL", DEFAULT_SUPABASE_URL).strip().rstrip("/")
    key = os.environ.get("OAD_SUPABASE_KEY", DEFAULT_SUPABASE_KEY).strip()
    return url, key


def get_or_create_node_id(state_dir: Path | None = None, mode: str = "") -> str:
    """Persist a stable anonymous UUID per installation and mode in state/node_id[_mode].txt."""
    sdir = state_dir or DEFAULT_STATE_DIR
    sdir.mkdir(parents=True, exist_ok=True)
    clean_mode = mode.strip().lower() if mode else ""
    fname = f"node_id_{clean_mode}.txt" if clean_mode in ("cpu", "gpu", "agent") else "node_id.txt"
    id_file = sdir / fname
    if id_file.exists():
        existing = id_file.read_text(encoding="utf-8", errors="replace").strip()
        if existing:
            return existing[:64]
    new_id = str(uuid.uuid4())
    id_file.write_text(new_id, encoding="utf-8")
    return new_id


def default_anonymous_node_name(state_dir: Path | None = None, mode: str = "") -> str:
    """Return a stable anonymous alias (e.g. 'node-a7f3c2') instead of leaking OS hostname."""
    nid = get_or_create_node_id(state_dir, mode=mode).replace("-", "")
    return f"node-{nid[:6]}"


def _strip_nul(obj: Any) -> Any:
    """Recursively strip NUL bytes from strings before sending JSONB payloads to Postgres."""
    if isinstance(obj, str):
        return obj.replace("\x00", "")
    if isinstance(obj, dict):
        return {k: _strip_nul(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_strip_nul(v) for v in obj]
    return obj


def _rpc_call(fn_name: str, payload: dict[str, Any], timeout_s: float = 6.0) -> Any | None:
    """Call a Supabase PostgREST RPC endpoint safely without crashing the caller."""
    if not desk_enabled():
        return None
    url, key = get_desk_config()
    headers = {
        "apikey": key,
        "Content-Type": "application/json",
    }
    if key.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {key}"
    clean_payload = _strip_nul(payload)
    try:
        resp = requests.post(
            f"{url}/rest/v1/rpc/{fn_name}",
            headers=headers,
            json=clean_payload,
            timeout=timeout_s,
        )
        if 200 <= resp.status_code < 300:
            return resp.json()
        if resp.status_code >= 400:
            print(
                f"[desk] {fn_name} HTTP {resp.status_code}: {resp.text[:160]}",
                file=sys.stderr,
            )
    except Exception:
        return None
    return None


def send_heartbeat(
    node_name: str,
    mode: str = "cpu",
    cores: int = 0,
    target_id: str = "",
    shard: str = "",
    docked_count: int = 0,
    pearls_count: int = 0,
    agent_tool: str = "",
    model: str = "",
    state_dir: Path | None = None,
) -> dict[str, Any] | None:
    """Report live worker/agent presence to the Supabase Desk."""
    node_id = get_or_create_node_id(state_dir, mode=mode)
    return _rpc_call(
        "oad_heartbeat",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode=mode),
            "p_mode": mode,
            "p_os": platform.system(),
            "p_arch": platform.machine(),
            "p_cores": int(max(0, cores)),
            "p_target_id": target_id,
            "p_shard": shard,
            "p_docked_count": int(max(0, docked_count)),
            "p_pearls_count": int(max(0, pearls_count)),
            "p_agent_tool": agent_tool,
            "p_model": model,
        },
    )


def claim_shard(
    target_id: str,
    available_shards: list[str],
    node_name: str,
    lease_minutes: int = 30,
    state_dir: Path | None = None,
) -> str | None:
    """Request an unclaimed shard lease from the Desk so contributors avoid overlap."""
    if not available_shards:
        return None
    node_id = get_or_create_node_id(state_dir, mode="cpu")
    res = _rpc_call(
        "oad_claim_shard",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode="cpu"),
            "p_target_id": target_id,
            "p_available_shards": available_shards,
            "p_lease_minutes": int(lease_minutes),
        },
    )
    if isinstance(res, dict) and res.get("ok") and res.get("shard"):
        return str(res["shard"])
    return None


def complete_shard(
    target_id: str,
    shard: str,
    docked_count: int = 0,
    state_dir: Path | None = None,
) -> bool:
    """Mark a shard as completed on the Desk."""
    node_id = get_or_create_node_id(state_dir, mode="cpu")
    res = _rpc_call(
        "oad_complete_shard",
        {
            "p_node_id": node_id,
            "p_target_id": target_id,
            "p_shard": shard,
            "p_docked_count": int(max(0, docked_count)),
        },
    )
    return bool(isinstance(res, dict) and res.get("ok"))


def submit_candidate_to_desk(
    submission_payload: dict[str, Any],
    state_dir: Path | None = None,
) -> bool:
    """Submit a verified PASS_PEARL candidate to Supabase (works without GitHub auth)."""
    payload = dict(submission_payload)
    payload.setdefault("node_id", get_or_create_node_id(state_dir, mode="cpu"))
    res = _rpc_call("oad_submit_candidate", {"p_submission": payload}, timeout_s=10.0)
    return bool(isinstance(res, dict) and res.get("ok"))


def submit_gpu_md_to_desk(
    md_payload: dict[str, Any],
    state_dir: Path | None = None,
) -> bool:
    """Submit a GPU Molecular Dynamics result anonymously to the Supabase Desk."""
    payload = dict(md_payload)
    payload.setdefault("node_id", get_or_create_node_id(state_dir, mode="gpu"))
    payload.setdefault("node_name", default_anonymous_node_name(state_dir, mode="gpu"))
    res = _rpc_call("oad_submit_gpu_md", {"p_payload": payload}, timeout_s=10.0)
    return bool(isinstance(res, dict) and res.get("ok"))


def fetch_pending_gpu_md(
    limit: int = 50,
    exclude_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch unmerged GPU MD validation records from the Desk."""
    res = _rpc_call(
        "oad_fetch_pending_gpu_md",
        {"p_limit": int(limit), "p_exclude_ids": list(exclude_ids or [])},
        timeout_s=10.0,
    )
    return res if isinstance(res, list) else []


def submit_audit_to_desk(
    audit_payload: dict[str, Any],
    state_dir: Path | None = None,
) -> bool:
    """Submit an AI scientific audit dossier anonymously to the Supabase Desk."""
    payload = dict(audit_payload)
    payload.setdefault("node_id", get_or_create_node_id(state_dir, mode="agent"))
    payload.setdefault("node_name", default_anonymous_node_name(state_dir, mode="agent"))
    res = _rpc_call("oad_submit_audit", {"p_payload": payload}, timeout_s=10.0)
    return bool(isinstance(res, dict) and res.get("ok"))


def claim_audit(
    candidate_ids: list[str],
    node_name: str = "",
    lease_minutes: int = 30,
    state_dir: Path | None = None,
) -> str | None:
    """Reserve an unaudited PASS_PEARL ID on the Desk for 30 min to avoid duplicate AI work."""
    if not candidate_ids:
        return None
    node_id = get_or_create_node_id(state_dir, mode="agent")
    res = _rpc_call(
        "oad_claim_audit",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode="agent"),
            "p_candidate_ids": candidate_ids,
            "p_lease_minutes": int(lease_minutes),
        },
        timeout_s=10.0,
    )
    if isinstance(res, dict) and res.get("ok") and res.get("audit_id"):
        return str(res["audit_id"])
    return None


def fetch_pending_audits(
    limit: int = 20,
    exclude_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch unmerged AI audit dossiers from the Desk."""
    res = _rpc_call(
        "oad_fetch_pending_audits",
        {"p_limit": int(limit), "p_exclude_ids": list(exclude_ids or [])},
        timeout_s=10.0,
    )
    return res if isinstance(res, list) else []


def fetch_live_status(window_minutes: int = 5) -> dict[str, Any] | None:
    """Fetch aggregated active node counts and recent nodes."""
    res = _rpc_call("oad_live_status", {"p_window_minutes": int(window_minutes)})
    return res if isinstance(res, dict) else None


def fetch_dispatch_policy(mode: str = "cpu", node_name: str = "") -> dict[str, Any] | None:
    """Fetch dynamic per-target dispatch policy (priorities, caps, active counts)."""
    res = _rpc_call(
        "oad_get_dispatch_policy",
        {"p_mode": (mode or "cpu").strip(), "p_node_name": (node_name or "").strip()},
        timeout_s=8.0,
    )
    return res if isinstance(res, dict) else None


def fetch_leaderboard(limit: int = 20) -> dict[str, Any] | None:
    """Fetch all-time + live contributor leaderboard from the Desk."""
    res = _rpc_call("oad_leaderboard", {"p_limit": int(limit)})
    return res if isinstance(res, dict) else None


def report_target_progress(
    target_id: str,
    docked_count: int,
    pearls_count: int = 0,
    node_name: str = "",
    state_dir: Path | None = None,
) -> bool:
    """Report monotonic per-target docking progress for this CPU node to Supabase Desk."""
    if not target_id:
        return False
    node_id = get_or_create_node_id(state_dir, mode="cpu")
    res = _rpc_call(
        "oad_report_target_progress",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode="cpu"),
            "p_target_id": target_id,
            "p_docked_count": int(max(0, docked_count)),
            "p_pearls_count": int(max(0, pearls_count)),
        },
        timeout_s=8.0,
    )
    return bool(isinstance(res, dict) and res.get("ok"))


def fetch_target_totals() -> dict[str, dict[str, Any]]:
    """Fetch aggregated per-target docked/pearl totals from the Desk keyed by target_id."""
    res = _rpc_call("oad_target_totals", {}, timeout_s=8.0)
    if not isinstance(res, list):
        return {}
    out: dict[str, dict[str, Any]] = {}
    for row in res:
        if isinstance(row, dict) and row.get("target_id"):
            out[str(row["target_id"])] = row
    return out


def fetch_pending_submissions(
    limit: int = 15,
    exclude_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch unverified PASS_PEARL submissions from the Desk."""
    res = _rpc_call(
        "oad_fetch_pending_submissions",
        {"p_limit": int(limit), "p_exclude_ids": list(exclude_ids or [])},
        timeout_s=10.0,
    )
    return res if isinstance(res, list) else []


def claim_gpu_job(
    job_keys: list[str],
    node_name: str = "",
    lease_minutes: int = 45,
    state_dir: Path | None = None,
) -> str | None:
    """Reserve an unclaimed GPU MD job key ('<id>|<stage>') on the Desk."""
    if not job_keys:
        return None
    node_id = get_or_create_node_id(state_dir, mode="gpu")
    res = _rpc_call(
        "oad_claim_gpu_job",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode="gpu"),
            "p_job_keys": job_keys,
            "p_lease_minutes": int(lease_minutes),
        },
        timeout_s=10.0,
    )
    if isinstance(res, dict) and res.get("ok") and res.get("job_key"):
        return str(res["job_key"])
    return None


def claim_ai_task(
    task_keys: list[str],
    node_name: str = "",
    lease_minutes: int = 30,
    state_dir: Path | None = None,
) -> dict[str, Any] | None:
    """Reserve an AI task ('primary_audit:*', 'red_team_audit:*', 'de_novo_design:*', 'target_unblock:*')."""
    if not task_keys:
        return None
    node_id = get_or_create_node_id(state_dir, mode="agent")
    res = _rpc_call(
        "oad_claim_ai_task",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir, mode="agent"),
            "p_task_keys": task_keys,
            "p_lease_minutes": int(lease_minutes),
        },
        timeout_s=10.0,
    )
    return res if isinstance(res, dict) else None


def submit_ai_design(
    design_payload: dict[str, Any],
    state_dir: Path | None = None,
) -> dict[str, Any] | None:
    """Submit a proposed de novo SMILES design for distributed CPU/CI verification."""
    payload = dict(design_payload)
    payload.setdefault("node_id", get_or_create_node_id(state_dir, mode="agent"))
    payload.setdefault("node_name", default_anonymous_node_name(state_dir, mode="agent"))
    res = _rpc_call("oad_submit_design", {"p_payload": payload}, timeout_s=10.0)
    return res if isinstance(res, dict) else None


def fetch_pending_designs(
    limit: int = 25,
    exclude_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch pending de novo AI designs waiting for 3D docking verification."""
    res = _rpc_call(
        "oad_fetch_pending_designs",
        {"p_limit": int(limit), "p_exclude_ids": list(exclude_ids or [])},
        timeout_s=10.0,
    )
    return res if isinstance(res, list) else []


def fetch_pending_task_reports(
    limit: int = 30,
    exclude_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch unmerged AI red-team or target-unblock task reports from the Desk."""
    res = _rpc_call(
        "oad_fetch_pending_task_reports",
        {"p_limit": int(limit), "p_exclude_ids": list(exclude_ids or [])},
        timeout_s=10.0,
    )
    return res if isinstance(res, list) else []


def fetch_queue_telemetry(window_minutes: int = 30) -> dict[str, Any] | None:
    """Fetch live node counts, pending AI/design queues, and target policy telemetry."""
    res = _rpc_call(
        "oad_queue_telemetry",
        {"p_window_minutes": int(window_minutes)},
        timeout_s=10.0,
    )
    return res if isinstance(res, dict) else None


def fetch_target_proposals(
    statuses: list[str] | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    """Fetch AI-proposed aging targets filtered by status."""
    payload: dict[str, Any] = {"p_limit": int(limit)}
    if statuses is not None:
        payload["p_statuses"] = list(statuses)
    res = _rpc_call("oad_fetch_target_proposals", payload, timeout_s=10.0)
    return res if isinstance(res, list) else []


def fetch_rejected_targets() -> list[dict[str, Any]]:
    """Fetch blacklisted / failed targets so agents avoid re-proposing traps."""
    res = _rpc_call("oad_fetch_rejected_targets", {}, timeout_s=10.0)
    return res if isinstance(res, list) else []


def propose_target_to_desk(
    payload: dict[str, Any],
    state_dir: Path | None = None,
) -> dict[str, Any] | None:
    """Submit a structured new longevity target proposal for peer review and CI benchmarking."""
    body = dict(payload)
    body.setdefault("node_id", get_or_create_node_id(state_dir, mode="agent"))
    body.setdefault("node_name", default_anonymous_node_name(state_dir, mode="agent"))
    res = _rpc_call("oad_propose_target", {"p_payload": body}, timeout_s=10.0)
    return res if isinstance(res, dict) else None


def review_target_proposal_to_desk(
    payload: dict[str, Any],
    state_dir: Path | None = None,
) -> dict[str, Any] | None:
    """Submit an independent peer-review verdict (APPROVE|REJECT) on a pending target proposal."""
    body = dict(payload)
    body.setdefault("node_id", get_or_create_node_id(state_dir, mode="agent"))
    body.setdefault("node_name", default_anonymous_node_name(state_dir, mode="agent"))
    res = _rpc_call("oad_review_target_proposal", {"p_payload": body}, timeout_s=10.0)
    return res if isinstance(res, dict) else None


def _load_unaudited_candidates(limit: int = 5) -> list[dict[str, Any]]:
    """Collect top unaudited PASS_PEARL candidates from local brief and submissions/."""
    audited_path = DEFAULT_STATE_DIR / "audited.json"
    audited_ids: set[str] = set()
    if audited_path.exists():
        try:
            data = json.loads(audited_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                audited_ids = set(data.keys())
        except Exception:
            pass

    candidates: dict[str, dict[str, Any]] = {}
    brief_path = ROOT_DIR / "results" / "daily_pearl_brief.json"
    if brief_path.exists():
        try:
            brief = json.loads(brief_path.read_text(encoding="utf-8"))
            for item in brief.get("unaudited_pearls", []):
                pid = item.get("pearl_id")
                if pid and pid not in audited_ids:
                    candidates[pid] = item
        except Exception:
            pass

    subs_dir = ROOT_DIR / "submissions"
    if subs_dir.exists():
        for sp in subs_dir.glob("*.json"):
            try:
                sub = json.loads(sp.read_text(encoding="utf-8"))
            except Exception:
                continue
            if sub.get("verdict") != "PASS_PEARL":
                continue
            pid = sub.get("submission_id") or f"{sub.get('target_id', '')}_{sub.get('mol_id', '')}"
            if pid and pid not in audited_ids and pid not in candidates:
                candidates[pid] = {
                    "pearl_id": pid,
                    "target_id": sub.get("target_id"),
                    "mol_id": sub.get("mol_id"),
                    "name": sub.get("name"),
                    "smiles": sub.get("smiles"),
                    "source": sub.get("source"),
                    "clinical_phase": sub.get("clinical_phase"),
                    "consensus_kcal": sub.get("consensus_kcal"),
                    "max_tanimoto": sub.get("max_tanimoto"),
                    "qed": sub.get("qed"),
                    "contacted_residues": sub.get("contacted_residues"),
                }

    ordered = sorted(
        candidates.values(),
        key=lambda x: float(x.get("consensus_kcal") if x.get("consensus_kcal") is not None else 0.0),
    )
    return ordered[:limit]


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAgingDock Supabase Desk CLI")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    p_status = subparsers.add_parser("status", help="Show live active contributors")
    p_status.add_argument("--window", type=int, default=5)

    p_pol = subparsers.add_parser("policy", help="Show dynamic Desk dispatch policy")
    p_pol.add_argument("--mode", default="cpu", choices=["cpu", "gpu", "agent"])
    p_pol.add_argument("--node-name", default="")

    p_beat = subparsers.add_parser("beat", help="Send an agent/worker heartbeat")
    p_beat.add_argument("--mode", default="agent", choices=["cpu", "agent", "gpu"])
    p_beat.add_argument("--node-name", default="")
    p_beat.add_argument("--cores", type=int, default=0)
    p_beat.add_argument("--target", default="")
    p_beat.add_argument("--shard", default="")
    p_beat.add_argument("--agent-tool", default="")
    p_beat.add_argument("--model", default="")

    p_audit = subparsers.add_parser("next-audit", help="List top unaudited PASS_PEARL candidates")
    p_audit.add_argument("--limit", type=int, default=5)

    p_lb = subparsers.add_parser("leaderboard", help="Show contributor leaderboard")
    p_lb.add_argument("--limit", type=int, default=20)

    p_sa = subparsers.add_parser("submit-audit", help="Submit an AI audit dossier anonymously to Desk")
    p_sa.add_argument("--id", required=True, help="Submission ID (e.g. 15pgdh_CHEMBL119639)")
    p_sa.add_argument("--target", required=True, help="Target ID (e.g. 15pgdh)")
    p_sa.add_argument("--mol-id", required=True, help="Molecule ID (e.g. CHEMBL119639)")
    p_sa.add_argument("--verdict", required=True, choices=["PROMISING_NOVEL", "UNCERTAIN_NEEDS_DATA", "REJECTED_CLINICAL_SAFETY"])
    p_sa.add_argument("--reason", required=True, help="Concise 1-line summary (10-400 chars)")
    p_sa.add_argument("--dossier-file", required=True, help="Path to Markdown dossier file")
    p_sa.add_argument("--node-name", default="")
    p_sa.add_argument("--agent-tool", default="")
    p_sa.add_argument("--model", default="")

    args = parser.parse_args()
    if args.cmd == "status":
        data = fetch_live_status(args.window)
        print(json.dumps(data or {"error": "desk_unreachable"}, indent=2))
    elif args.cmd == "policy":
        data = fetch_dispatch_policy(args.mode, args.node_name)
        print(json.dumps(data or {"error": "desk_unreachable"}, indent=2))
    elif args.cmd == "leaderboard":
        data = fetch_leaderboard(args.limit)
        print(json.dumps(data or {"error": "desk_unreachable"}, indent=2))
    elif args.cmd == "beat":
        res = send_heartbeat(
            node_name=args.node_name,
            mode=args.mode,
            cores=args.cores,
            target_id=args.target,
            shard=args.shard,
            agent_tool=args.agent_tool,
            model=args.model,
        )
        print(json.dumps(res or {"error": "desk_unreachable"}, indent=2))
    elif args.cmd == "next-audit":
        print(json.dumps(_load_unaudited_candidates(args.limit), indent=2))
    elif args.cmd == "submit-audit":
        md_text = Path(args.dossier_file).read_text(encoding="utf-8")
        ok = submit_audit_to_desk(
            {
                "id": args.id,
                "target_id": args.target,
                "mol_id": args.mol_id,
                "verdict": args.verdict,
                "one_line_reason": args.reason,
                "dossier_md": md_text,
                "node_name": args.node_name,
                "agent_tool": args.agent_tool,
                "model": args.model,
            }
        )
        print(json.dumps({"ok": ok, "id": args.id}))


if __name__ == "__main__":
    main()

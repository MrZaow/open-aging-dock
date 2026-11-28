"""Lightweight client for the OpenAgingDock Supabase Desk (live nodes, shard leases, anonymous submissions)."""

from __future__ import annotations

import argparse
import json
import os
import platform
import socket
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


def get_or_create_node_id(state_dir: Path | None = None) -> str:
    """Persist a stable anonymous UUID per installation in state/node_id.txt."""
    sdir = state_dir or DEFAULT_STATE_DIR
    sdir.mkdir(parents=True, exist_ok=True)
    id_file = sdir / "node_id.txt"
    if id_file.exists():
        existing = id_file.read_text(encoding="utf-8", errors="replace").strip()
        if existing:
            return existing[:64]
    new_id = str(uuid.uuid4())
    id_file.write_text(new_id, encoding="utf-8")
    return new_id


def default_anonymous_node_name(state_dir: Path | None = None) -> str:
    """Return a stable anonymous alias (e.g. 'node-a7f3c2') instead of leaking OS hostname."""
    nid = get_or_create_node_id(state_dir).replace("-", "")
    return f"node-{nid[:6]}"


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
    try:
        resp = requests.post(
            f"{url}/rest/v1/rpc/{fn_name}",
            headers=headers,
            json=payload,
            timeout=timeout_s,
        )
        if 200 <= resp.status_code < 300:
            return resp.json()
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
    node_id = get_or_create_node_id(state_dir)
    return _rpc_call(
        "oad_heartbeat",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir),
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
    node_id = get_or_create_node_id(state_dir)
    res = _rpc_call(
        "oad_claim_shard",
        {
            "p_node_id": node_id,
            "p_node_name": node_name or default_anonymous_node_name(state_dir),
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
    node_id = get_or_create_node_id(state_dir)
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
    payload.setdefault("node_id", get_or_create_node_id(state_dir))
    res = _rpc_call("oad_submit_candidate", {"p_submission": payload}, timeout_s=10.0)
    return bool(isinstance(res, dict) and res.get("ok"))


def fetch_live_status(window_minutes: int = 5) -> dict[str, Any] | None:
    """Fetch aggregated active node counts and recent nodes."""
    res = _rpc_call("oad_live_status", {"p_window_minutes": int(window_minutes)})
    return res if isinstance(res, dict) else None


def fetch_leaderboard(limit: int = 20) -> dict[str, Any] | None:
    """Fetch all-time + live contributor leaderboard from the Desk."""
    res = _rpc_call("oad_leaderboard", {"p_limit": int(limit)})
    return res if isinstance(res, dict) else None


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

    args = parser.parse_args()
    if args.cmd == "status":
        data = fetch_live_status(args.window)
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


if __name__ == "__main__":
    main()

"""GPU Molecular Dynamics worker: validates top PASS_PEARL poses at 310 K via OpenMM."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import socket
import sys
import threading
import time
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from build_site import build_site
from desk_client import default_anonymous_node_name, send_heartbeat, submit_gpu_md_to_desk
from gpu_md_validate import GPU_MD_PATH, save_gpu_md_result, validate_candidate_md

STATE_DIR = ROOT_DIR / "state"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
AUDITED_PATH = STATE_DIR / "audited.json"


def _select_candidates(max_candidates: int) -> list[dict]:
    """Select top un-validated PASS_PEARL submissions (PROMISING_NOVEL first, then best consensus_kcal)."""
    done_ids: set[str] = set()
    if GPU_MD_PATH.exists():
        try:
            done_ids = set(json.loads(GPU_MD_PATH.read_text(encoding="utf-8")).keys())
        except Exception:
            done_ids = set()

    audited: dict[str, dict] = {}
    if AUDITED_PATH.exists():
        try:
            audited = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        except Exception:
            audited = {}

    pool: list[tuple[int, float, dict]] = []
    for sp in sorted(SUBMISSIONS_DIR.glob("*.json")):
        try:
            sub = json.loads(sp.read_text(encoding="utf-8"))
        except Exception:
            continue
        if sub.get("verdict") != "PASS_PEARL":
            continue
        sid = sub.get("submission_id") or f"{sub.get('target_id','')}_{sub.get('mol_id','')}"
        if not sid or sid in done_ids:
            continue
        verdict = (audited.get(sid) or {}).get("verdict", "")
        tier = 0 if verdict == "PROMISING_NOVEL" else (2 if verdict == "REJECTED_CLINICAL_SAFETY" else 1)
        score = float(sub.get("consensus_kcal") if sub.get("consensus_kcal") is not None else 0.0)
        pool.append((tier, score, sub))

    pool.sort(key=lambda item: (item[0], item[1]))
    return [item[2] for item in pool[:max_candidates]]


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAgingDock GPU Molecular Dynamics worker (OpenMM 310 K).")
    parser.add_argument("--max-candidates", type=int, default=20)
    parser.add_argument("--ps", type=float, default=50.0)
    parser.add_argument("--replicates", type=int, default=1)
    parser.add_argument("--deep", action="store_true", help="Level-2 validation (3x100 ps + ΔE interaction)")
    parser.add_argument("--node-name", default="")
    parser.add_argument("--no-desk", action="store_true")
    args = parser.parse_args()
    if args.deep:
        args.ps = max(args.ps, 100.0)
        args.replicates = max(args.replicates, 3)
    args.node_name = (args.node_name or os.environ.get("OAD_NODE", "")).strip() or default_anonymous_node_name(STATE_DIR, mode="gpu")

    candidates = _select_candidates(args.max_candidates)
    if not candidates:
        print("[gpu-worker] All eligible PASS_PEARL candidates already have GPU MD validations.")
        return

    hb_state = {
        "target_id": candidates[0]["target_id"],
        "shard": "gpu-md-310K",
        "docked_count": 0,
        "pearls_count": 0,
    }
    hb_stop = threading.Event()
    if not args.no_desk:
        send_heartbeat(
            node_name=args.node_name,
            mode="gpu",
            cores=1,
            target_id=hb_state["target_id"],
            shard=hb_state["shard"],
            state_dir=STATE_DIR,
        )

        def _beat_loop() -> None:
            while not hb_stop.wait(90.0):
                snap = dict(hb_state)
                send_heartbeat(
                    node_name=args.node_name,
                    mode="gpu",
                    cores=1,
                    target_id=snap["target_id"],
                    shard=snap["shard"],
                    docked_count=snap["docked_count"],
                    pearls_count=snap["pearls_count"],
                    state_dir=STATE_DIR,
                )

        threading.Thread(target=_beat_loop, daemon=True).start()

    try:
        for idx, sub in enumerate(candidates, 1):
            tid = sub["target_id"]
            mid = sub["mol_id"]
            hb_state["target_id"] = tid
            hb_state["shard"] = f"md:{sub.get('name', mid)}"
            print(f"[gpu-worker {idx}/{len(candidates)}] Running {args.ps} ps MD at 310 K for {tid}_{mid}...")
            try:
                res = validate_candidate_md(
                    target_id=tid,
                    mol_id=mid,
                    smiles=sub["smiles"],
                    name=sub.get("name", mid),
                    pose_pdbqt=sub.get("pose_pdbqt", ""),
                    ps=args.ps,
                    replicates=args.replicates,
                )
            except Exception as exc:
                print(f"  -> SKIP ({tid}_{mid}): {exc}")
                continue
            save_gpu_md_result(res)
            if not args.no_desk:
                submit_gpu_md_to_desk({**res, "node_name": args.node_name}, state_dir=STATE_DIR)
            hb_state["docked_count"] += 1
            if res["verdict"] == "STABLE_BINDER":
                hb_state["pearls_count"] += 1
            print(
                f"  -> {res['verdict']} | RMSD={res['rmsd_mean_A']} A | "
                f"contacts={res['contact_persistence_pct']}% | {res['elapsed_s']}s ({res['platform']})"
            )
            time.sleep(0.2)
    finally:
        hb_stop.set()

    build_site()
    print("[gpu-worker] Finished and rebuilt observatory site.")


if __name__ == "__main__":
    main()

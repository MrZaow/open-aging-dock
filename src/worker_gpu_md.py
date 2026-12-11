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
from typing import Callable

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from auto_update import has_remote_update, trigger_auto_update
from build_site import build_site
from desk_client import claim_gpu_job, default_anonymous_node_name, fetch_dispatch_policy, send_heartbeat, submit_gpu_md_to_desk
from gpu_md_explicit_water import run_explicit_water_md
from gpu_md_validate import GPU_MD_PATH, save_gpu_md_result, validate_candidate_md
from verify_candidate import is_clinical_repurposing_phase

STATE_DIR = ROOT_DIR / "state"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
AUDITED_PATH = STATE_DIR / "audited.json"
STAGE4_FINALISTS = {"cd38_CD38_W3_02", "nlrp3_NLRP3_W3_12", "15pgdh_AI_PERI_08", "15pgdh_BROAD_02565"}


def _load_submissions_map() -> dict[str, dict]:
    subs: dict[str, dict] = {}
    if not SUBMISSIONS_DIR.exists():
        return subs
    for sp in sorted(SUBMISSIONS_DIR.glob("*.json")):
        try:
            sub = json.loads(sp.read_text(encoding="utf-8"))
        except Exception:
            continue
        sid = sub.get("submission_id") or f"{sub.get('target_id', '')}_{sub.get('mol_id', '')}"
        if not sid:
            continue
        if sub.get("verdict") != "PASS_PEARL" and sid not in STAGE4_FINALISTS:
            continue
        subs[sid] = sub
    return subs


def _resolve_gpu_policy(no_desk: bool, node_name: str) -> tuple[list[str] | None, int]:
    """Fetch ordered GPU-eligible targets from Desk policy, or None for offline/fallback."""
    if no_desk:
        return None, 60
    pol = fetch_dispatch_policy(mode="gpu", node_name=node_name)
    if isinstance(pol, dict) and "gpu_targets" in pol:
        targets = [str(t) for t in (pol.get("gpu_targets") or []) if str(t).strip()]
        sleep_s = max(30, min(900, int(pol.get("idle_sleep_seconds") or 300)))
        return targets, sleep_s
    return None, 60


def _build_gpu_job_queue(
    max_jobs: int = 20,
    allow_explicit: bool = False,
    allowed_targets: list[str] | None = None,
    repurposing_only: bool = True,
) -> list[dict]:
    """Build prioritized 4-stage GPU MD jobs: Stage 4 (3x2ns+MMGBSA) -> Stage 1 (50ps) -> Stage 2 (3x100ps) -> Stage 3 (5ns TIP3P)."""
    gpu_done: dict[str, dict] = {}
    if GPU_MD_PATH.exists():
        try:
            gpu_done = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            gpu_done = {}

    audited: dict[str, dict] = {}
    if AUDITED_PATH.exists():
        try:
            audited = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        except Exception:
            audited = {}

    subs = _load_submissions_map()
    target_rank = {t: i for i, t in enumerate(allowed_targets)} if allowed_targets is not None else {}
    stage1_jobs: list[tuple[int, int, int, float, dict]] = []
    stage2_jobs: list[tuple[int, int, int, float, dict]] = []
    stage3_jobs: list[tuple[int, int, int, float, dict]] = []
    stage4_jobs: list[tuple[int, int, int, float, dict]] = []

    for sid, sub in subs.items():
        if repurposing_only and not is_clinical_repurposing_phase(sub.get("clinical_phase")):
            continue
        tid = str(sub.get("target_id") or "")
        trank = target_rank.get(tid, 999 if allowed_targets is not None else 0)
        aud_verdict = (audited.get(sid) or {}).get("verdict", "")
        tier = 0 if aud_verdict == "PROMISING_NOVEL" else (2 if aud_verdict == "REJECTED_CLINICAL_SAFETY" else 1)
        ph_l = str(sub.get("clinical_phase") or "").strip().lower()
        if ph_l in ("otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"):
            clin_rank = 0
        elif ph_l in ("phase 3", "phase 2/phase 3"):
            clin_rank = 1
        elif ph_l in ("phase 2", "phase 1/phase 2", "phase 1", "early phase 1"):
            clin_rank = 2
        else:
            clin_rank = 3
        score = float(sub.get("consensus_kcal") if sub.get("consensus_kcal") is not None else 0.0)
        cur = gpu_done.get(sid)

        if cur is not None:
            dur = float(cur.get("duration_ps") or 0.0)
            rep = int(cur.get("replicates") or 1)
            total_ps = dur * rep
            verdict = str(cur.get("verdict") or "")
            rmsd = float(cur.get("rmsd_mean_A") if cur.get("rmsd_mean_A") is not None else 99.0)
        else:
            dur = 0.0
            rep = 0
            total_ps = 0.0
            verdict = ""
            rmsd = 99.0

        # Stage 4 (3x2ns TIP3P + MM-GBSA + H-bonds) runs on all STABLE_EXPLICIT finalists
        # and explicit STAGE4_FINALISTS, prioritizing active GPU targets first.
        if allow_explicit and aud_verdict != "REJECTED_CLINICAL_SAFETY" and (
            verdict == "STABLE_EXPLICIT" or sid in STAGE4_FINALISTS
        ) and (rep < 3 or total_ps < 6000.0):
            stage4_jobs.append((trank, tier, clin_rank, rmsd, {
                "job_key": f"{sid}|3x2ns_explicit",
                "stage": "3x2ns_explicit",
                "ps": 2000.0,
                "replicates": 3,
                "sub": sub,
            }))
            continue

        if allowed_targets is not None and tid not in target_rank:
            continue

        if cur is None:
            stage1_jobs.append((trank, tier, clin_rank, score, {
                "job_key": f"{sid}|50ps",
                "stage": "50ps",
                "ps": 50.0,
                "replicates": 1,
                "sub": sub,
            }))
            continue

        if aud_verdict != "REJECTED_CLINICAL_SAFETY" and verdict in ("STABLE_BINDER", "MARGINAL_BINDER") and rep < 3 and total_ps < 5000.0:
            stage2_jobs.append((trank, tier, clin_rank, rmsd, {
                "job_key": f"{sid}|3x100ps",
                "stage": "3x100ps",
                "ps": 100.0,
                "replicates": 3,
                "sub": sub,
            }))
            continue

        if allow_explicit and aud_verdict != "REJECTED_CLINICAL_SAFETY" and total_ps < 5000.0 and (
            aud_verdict == "PROMISING_NOVEL" or (verdict == "STABLE_BINDER" and rep >= 3 and rmsd <= 2.5)
        ):
            stage3_jobs.append((trank, tier, clin_rank, rmsd, {
                "job_key": f"{sid}|5ns_explicit",
                "stage": "5ns_explicit",
                "ps": 5000.0,
                "replicates": 1,
                "sub": sub,
            }))

    stage4_jobs.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    stage1_jobs.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    stage2_jobs.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    stage3_jobs.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    combined = [x[4] for x in stage4_jobs] + [x[4] for x in stage1_jobs] + [x[4] for x in stage2_jobs] + [x[4] for x in stage3_jobs]
    return combined[:max_jobs]


def _explicit_md_result(
    sid: str,
    tid: str,
    mid: str,
    sub: dict,
    exp: dict,
    replicates: int,
    duration_ps: float,
    platform_label: str,
) -> dict:
    """Format explicit-water MD result (5 ns or 3x2 ns + MM-GBSA) for local save & Supabase push."""
    total_ps = float(exp.get("total_ps") or (replicates * duration_ps))
    return {
        "id": sid,
        "target_id": tid,
        "mol_id": mid,
        "name": exp.get("name", sub.get("name", mid)),
        "conformation": exp.get("conformation", ""),
        "verdict": exp["verdict"],
        "rmsd_mean_A": exp["rmsd_mean_A"],
        "rmsd_final_A": exp["rmsd_final_A"],
        "rmsd_max_A": exp["rmsd_max_A"],
        "rmsd_std_A": exp["rmsd_std_A"],
        "contact_persistence_pct": exp["contact_persistence_pct"],
        "contacts_mean": exp["contacts_mean"],
        "duration_ps": float(duration_ps),
        "total_ps": total_ps,
        "replicates": int(replicates),
        "interaction_kcal": exp.get("mmgbsa_kcal_mean"),
        "temp_k": float(exp.get("temp_k", 310.0)),
        "platform": platform_label,
        "elapsed_s": float(exp.get("total_elapsed_s", 0.0)),
        "extra_metrics": {
            "mmgbsa_kcal_mean": exp.get("mmgbsa_kcal_mean"),
            "mmgbsa_kcal_std": exp.get("mmgbsa_kcal_std"),
            "hbond_occupancy_pct": exp.get("hbond_occupancy_pct"),
            "top_hbonds": exp.get("top_hbonds") or [],
            "replicate_rmsd_means_A": exp.get("replicate_rmsd_means_A") or [],
            "total_ps": total_ps,
        },
        "validated_at_utc": exp.get("validated_at_utc"),
    }


def _run_gpu_job(
    job: dict,
    ps_override: float = 0.0,
    rep_override: int = 0,
    on_replicate_done: Callable[[int, int, float], None] | None = None,
) -> dict:
    sub = job["sub"]
    tid = sub["target_id"]
    mid = sub["mol_id"]
    sid = sub.get("submission_id") or f"{tid}_{mid}"
    stage = job["stage"]

    if stage == "3x2ns_explicit":
        cooldown_s = 120.0 if sys.platform == "darwin" else 0.0
        exp = run_explicit_water_md(
            target_id=tid,
            mol_id=mid,
            smiles=sub["smiles"],
            name=sub.get("name", mid),
            ns=2.0,
            platform_pref="auto",
            replicates=3,
            cooldown_s=cooldown_s,
            compute_mmgbsa=True,
            on_replicate_done=on_replicate_done,
        )
        return _explicit_md_result(
            sid, tid, mid, sub, exp,
            replicates=3,
            duration_ps=float(exp.get("prod_ps", 2000.0)),
            platform_label=f"{exp.get('platform', 'OpenMM')} (TIP3P 3x2ns+MMGBSA)",
        )

    if stage == "5ns_explicit":
        exp = run_explicit_water_md(
            target_id=tid,
            mol_id=mid,
            smiles=sub["smiles"],
            name=sub.get("name", mid),
            ns=5.0,
            platform_pref="auto",
            replicates=1,
            compute_mmgbsa=True,
            on_replicate_done=on_replicate_done,
        )
        return _explicit_md_result(
            sid, tid, mid, sub, exp,
            replicates=1,
            duration_ps=float(exp.get("prod_ps", 5000.0)),
            platform_label=f"{exp.get('platform', 'OpenMM')} (TIP3P 5ns)",
        )

    ps = max(float(ps_override or 0.0), float(job["ps"]))
    reps = max(int(rep_override or 0), int(job["replicates"]))
    return validate_candidate_md(
        target_id=tid,
        mol_id=mid,
        smiles=sub["smiles"],
        name=sub.get("name", mid),
        pose_pdbqt=sub.get("pose_pdbqt", ""),
        ps=ps,
        replicates=reps,
    )


def _maybe_auto_update(enabled: bool, hb_stop: threading.Event, reason: str) -> None:
    """Safely check origin/main between GPU MD jobs and restart with latest code."""
    if enabled and has_remote_update(ROOT_DIR, STATE_DIR):
        hb_stop.set()
        trigger_auto_update(ROOT_DIR, reason=reason)


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAgingDock GPU Molecular Dynamics worker (OpenMM 310 K).")
    parser.add_argument("--max-candidates", type=int, default=20)
    parser.add_argument("--ps", type=float, default=50.0)
    parser.add_argument("--replicates", type=int, default=1)
    parser.add_argument("--deep", action="store_true", help="Level-2 validation (3x100 ps + ΔE interaction)")
    parser.add_argument("--allow-explicit", action="store_true", help="Enable Stage 3 (5 ns explicit TIP3P water MD) when Stage 1/2 are done.")
    parser.add_argument("--perpetual", action="store_true", help="Keep polling/running through Stages 1 -> 2 -> 3 continuously.")
    parser.add_argument("--auto-update", action="store_true", help="Restart cleanly on new origin/main commits (code 42 or execv).")
    parser.add_argument("--node-name", default="")
    parser.add_argument("--no-desk", action="store_true")
    parser.add_argument("--include-catalog", action="store_true", help="Also run GPU MD on non-clinical catalog/de-novo hits (or set OAD_INCLUDE_CATALOG=1).")
    args = parser.parse_args()
    args.auto_update = bool(args.auto_update or os.environ.get("OAD_AUTO_UPDATE", "").strip() == "1")
    args.include_catalog = bool(args.include_catalog or os.environ.get("OAD_INCLUDE_CATALOG", "").strip() == "1")
    repurposing_only = not args.include_catalog
    if args.deep:
        args.ps = max(args.ps, 100.0)
        args.replicates = max(args.replicates, 3)
    if args.perpetual:
        args.allow_explicit = True
    args.node_name = (args.node_name or os.environ.get("OAD_NODE", "")).strip() or default_anonymous_node_name(STATE_DIR, mode="gpu")
    print(f"[gpu-worker] Starting node={args.node_name} | repurposing_only={repurposing_only} | allow_explicit={args.allow_explicit}")

    allowed_targets, _ = _resolve_gpu_policy(args.no_desk, args.node_name)
    if allowed_targets == [] and not args.perpetual:
        print("[gpu-worker] GPU targets paused by Desk policy — skipping MD pass cleanly.")
        return

    queue = _build_gpu_job_queue(
        max_jobs=max(args.max_candidates, 30),
        allow_explicit=args.allow_explicit,
        allowed_targets=allowed_targets,
        repurposing_only=repurposing_only,
    )
    if not queue and not args.perpetual:
        print("[gpu-worker] All eligible PASS_PEARL candidates already have GPU MD validations.")
        return

    hb_state = {
        "target_id": queue[0]["sub"]["target_id"] if queue else (allowed_targets[0] if allowed_targets else "cd38"),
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

    done_count = 0
    try:
        while True:
            allowed_targets, idle_sleep_s = _resolve_gpu_policy(args.no_desk, args.node_name)
            if allowed_targets == []:
                hb_state["shard"] = "idle:gpu-paused"
                if not args.perpetual:
                    print("[gpu-worker] GPU targets paused by Desk policy.")
                    break
                _maybe_auto_update(args.auto_update, hb_stop, reason="gpu-paused")
                print(f"[gpu-worker] GPU targets paused by Desk policy — sleeping {idle_sleep_s}s (0% GPU)...")
                time.sleep(idle_sleep_s)
                continue
            queue = _build_gpu_job_queue(
                max_jobs=max(args.max_candidates, 30),
                allow_explicit=args.allow_explicit,
                allowed_targets=allowed_targets,
                repurposing_only=repurposing_only,
            )
            if not queue:
                if not args.perpetual:
                    break
                _maybe_auto_update(args.auto_update, hb_stop, reason="gpu-queue-empty")
                print("[gpu-worker] Queue empty across Stages 1-4 — waiting 60s for new CPU/AI hits...")
                time.sleep(60.0)
                continue

            job = None
            if not args.no_desk:
                job_keys = [j["job_key"] for j in queue]
                lease_min = (
                    720
                    if any(j["stage"] == "3x2ns_explicit" for j in queue[:5])
                    else (360 if any(j["stage"] == "5ns_explicit" for j in queue[:5]) else 90)
                )
                claimed_key = claim_gpu_job(job_keys, node_name=args.node_name, lease_minutes=lease_min, state_dir=STATE_DIR)
                if claimed_key:
                    job = next((j for j in queue if j["job_key"] == claimed_key), None)
            if job is None:
                if not args.no_desk and not args.perpetual:
                    print("[gpu-worker] All eligible GPU jobs are claimed/completed on Desk.")
                    break
                if not args.no_desk and args.perpetual:
                    _maybe_auto_update(args.auto_update, hb_stop, reason="gpu-claimed-wait")
                    print("[gpu-worker] All eligible GPU jobs currently claimed — waiting 60s...")
                    time.sleep(60.0)
                    continue
                job = queue[0]

            sub = job["sub"]
            tid = sub["target_id"]
            mid = sub["mol_id"]
            stage = job["stage"]
            hb_state["target_id"] = tid
            hb_state["shard"] = f"md:{stage}:{sub.get('name', mid)}"
            print(f"[gpu-worker #{done_count + 1}] Stage={stage} at 310 K for {tid}_{mid}...")

            def _on_rep(
                done_rep: int,
                total_reps: int,
                _rmsd_mean: float,
                _stage: str = stage,
                _label: str = str(sub.get("name", mid)),
            ) -> None:
                hb_state["shard"] = f"md:{_stage}:{_label}:r{done_rep}/{total_reps}"

            try:
                res = _run_gpu_job(
                    job,
                    ps_override=args.ps,
                    rep_override=args.replicates,
                    on_replicate_done=_on_rep,
                )
            except Exception as exc:
                print(f"  -> SKIP ({job['job_key']}): {exc}")
                # Save a marker so local loop doesn't retry the same broken ligand infinitely
                if stage == "50ps":
                    save_gpu_md_result({
                        "id": sub.get("submission_id") or f"{tid}_{mid}",
                        "target_id": tid,
                        "mol_id": mid,
                        "name": sub.get("name", mid),
                        "verdict": "UNSTABLE_EJECTED",
                        "rmsd_mean_A": 99.0,
                        "duration_ps": 1.0,
                        "replicates": 1,
                        "platform": "skip_error",
                        "elapsed_s": 0.0,
                    })
                time.sleep(1.0)
                continue

            save_gpu_md_result(res)
            if not args.no_desk:
                submit_gpu_md_to_desk({**res, "job_key": job["job_key"], "node_name": args.node_name}, state_dir=STATE_DIR)
            hb_state["docked_count"] += 1
            if res["verdict"] in ("STABLE_BINDER", "STABLE_EXPLICIT"):
                hb_state["pearls_count"] += 1
            done_count += 1
            print(
                f"  -> {res['verdict']} | RMSD={res['rmsd_mean_A']} A | "
                f"contacts={res['contact_persistence_pct']}% | {res['elapsed_s']}s ({res['platform']})"
            )
            _maybe_auto_update(args.auto_update, hb_stop, reason="post-gpu-job")
            if not args.perpetual and done_count >= args.max_candidates:
                break
            time.sleep(0.2)
    finally:
        hb_stop.set()

    build_site()
    print(f"[gpu-worker] Finished ({done_count} jobs) and rebuilt observatory site.")


if __name__ == "__main__":
    main()

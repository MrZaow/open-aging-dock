"""Pure-Python per-replicate checkpoint & aggregation helpers for explicit-water GPU MD."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np


def _checkpoint_path(checkpoint_dir: Path, sub_id: str, prod_ps: float, n_reps: int) -> Path:
    """Return deterministic checkpoint path for a candidate + MD budget."""
    safe_sub = "".join(ch if ch.isalnum() or ch in ("_", "-", ".") else "_" for ch in str(sub_id))
    return Path(checkpoint_dir) / f"{safe_sub}_{int(round(float(prod_ps)))}ps_{int(n_reps)}reps.json"


def _load_md_checkpoint(ckpt_path: Path, expected_meta: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Load validated per-replicate checkpoint records, or empty dict on mismatch/error."""
    if not ckpt_path.exists():
        return {}
    try:
        data = json.loads(ckpt_path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    if not isinstance(data, dict) or data.get("version") != 1:
        return {}
    meta = data.get("meta")
    if not isinstance(meta, dict):
        return {}
    for k, expected_val in expected_meta.items():
        if meta.get(k) != expected_val:
            return {}
    completed = data.get("completed")
    if not isinstance(completed, dict):
        return {}
    valid: dict[str, dict[str, Any]] = {}
    for rep_key, rec in completed.items():
        if isinstance(rec, dict) and isinstance(rec.get("rep_rmsds"), list) and rec["rep_rmsds"]:
            valid[str(rep_key)] = rec
    return valid


def _save_md_checkpoint_atomic(
    ckpt_path: Path,
    meta: dict[str, Any],
    completed: dict[str, dict[str, Any]],
) -> None:
    """Persist per-replicate checkpoint atomically via a temporary file."""
    ckpt_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "version": 1,
        "meta": meta,
        "completed": completed,
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    tmp_path = ckpt_path.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    os.replace(tmp_path, ckpt_path)


def _aggregate_replicate_records(
    records: list[dict[str, Any]],
    n_reps: int,
    prod_ps: float,
) -> dict[str, Any]:
    """Aggregate ordered per-replicate MD records into final explicit-water summary metrics."""
    all_rmsd_series: list[float] = []
    rep_means_A: list[float] = []
    rep_finals_A: list[float] = []
    rep_maxes_A: list[float] = []
    rep_tails_A: list[float] = []
    all_contact_counts: list[int] = []
    hbond_res_hits: dict[str, int] = {}
    frames_with_hbond = 0
    total_frames = 0
    all_de_vals: list[float] = []
    t_prod_total = 0.0

    for rec in records:
        rep_rmsds = [float(x) for x in (rec.get("rep_rmsds") or [])]
        if not rep_rmsds:
            continue
        all_rmsd_series.extend(rep_rmsds)
        rep_means_A.append(round(float(rec.get("rep_mean_A", np.mean(rep_rmsds))), 3))
        rep_finals_A.append(float(rec.get("rep_final_A", rep_rmsds[-1])))
        rep_maxes_A.append(float(rec.get("rep_max_A", max(rep_rmsds))))
        rep_tail_idx = max(0, int(len(rep_rmsds) * 0.8))
        rep_tails_A.append(float(rec.get("rep_tail_A", np.mean(rep_rmsds[rep_tail_idx:]))))
        all_contact_counts.extend(int(c) for c in (rec.get("contact_counts") or []))
        for rlabel, cnt in (rec.get("hbond_res_hits") or {}).items():
            hbond_res_hits[str(rlabel)] = hbond_res_hits.get(str(rlabel), 0) + int(cnt)
        frames_with_hbond += int(rec.get("frames_with_hbond") or 0)
        total_frames += int(rec.get("total_frames") or 0)
        all_de_vals.extend(float(x) for x in (rec.get("mmgbsa_de_kcal") or []))
        t_prod_total += float(rec.get("elapsed_s") or 0.0)

    total_prod_ps = float(prod_ps) * int(n_reps)
    ns_per_day = round((total_prod_ps / 1000.0) / (max(0.01, t_prod_total) / 86400.0), 2)
    eta_5ns_hours = round((5.0 / max(0.01, ns_per_day)) * 24.0, 2)

    rmsd_mean = round(float(np.mean(rep_means_A)), 3)
    rmsd_std = (
        round(float(np.std(rep_means_A)), 3)
        if int(n_reps) > 1
        else round(float(np.std(all_rmsd_series)), 3)
    )
    rmsd_last1ns = round(float(np.mean(rep_tails_A)), 3)
    rmsd_final = round(float(np.mean(rep_finals_A)), 3)
    rmsd_max = round(float(max(rep_maxes_A)), 3)
    persist_pct = round(
        100.0 * sum(1 for c in all_contact_counts if c >= 4) / max(1, len(all_contact_counts)),
        1,
    )
    contacts_mean = round(float(np.mean(all_contact_counts)) if all_contact_counts else 0.0, 1)
    verdict = (
        "STABLE_EXPLICIT"
        if (rmsd_mean <= 3.0 and persist_pct >= 80.0)
        else ("MARGINAL_EXPLICIT" if rmsd_mean <= 4.5 else "UNSTABLE_EXPLICIT")
    )
    hbond_occupancy_pct = round(100.0 * frames_with_hbond / max(1, total_frames), 1)
    top_hbonds = [
        {"residue": rlabel, "occupancy_pct": round(100.0 * cnt / max(1, total_frames), 1)}
        for rlabel, cnt in sorted(hbond_res_hits.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        if cnt > 0
    ]
    mmgbsa_kcal_mean = round(float(np.mean(all_de_vals)), 2) if all_de_vals else None
    mmgbsa_kcal_std = round(float(np.std(all_de_vals)), 2) if all_de_vals else None

    return {
        "all_rmsd_series": all_rmsd_series,
        "rep_means_A": rep_means_A,
        "rmsd_mean": rmsd_mean,
        "rmsd_std": rmsd_std,
        "rmsd_last1ns": rmsd_last1ns,
        "rmsd_final": rmsd_final,
        "rmsd_max": rmsd_max,
        "persist_pct": persist_pct,
        "contacts_mean": contacts_mean,
        "verdict": verdict,
        "hbond_occupancy_pct": hbond_occupancy_pct,
        "top_hbonds": top_hbonds,
        "mmgbsa_kcal_mean": mmgbsa_kcal_mean,
        "mmgbsa_kcal_std": mmgbsa_kcal_std,
        "t_prod_total": round(t_prod_total, 2),
        "total_prod_ps": total_prod_ps,
        "ns_per_day": ns_per_day,
        "eta_5ns_hours": eta_5ns_hours,
    }

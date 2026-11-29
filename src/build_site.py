"""Static 3Dmol.js observatory website generator (works offline via file:// and on GitHub Pages)."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR / "src") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "src"))

from desk_client import get_desk_config

TARGETS_DIR = ROOT_DIR / "targets"
RESULTS_DIR = ROOT_DIR / "results"
DOCS_DIR = ROOT_DIR / "docs"
POSES_DIR = DOCS_DIR / "poses"
STATE_DIR = ROOT_DIR / "state"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
DOSSIERS_DIR = ROOT_DIR / "dossiers"
DB_PATH = RESULTS_DIR / "open_aging_dock.db"
AUDITED_PATH = STATE_DIR / "audited.json"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"

DEFAULT_PILLARS = {
    "15pgdh": "Régénération musculaire",
    "cgas": "Inflammaging",
    "nlrp3": "Inflammaging",
    "cd38": "Métabolisme & NAD+",
    "sirt2": "Neuroprotection & Métabolisme",
    "usp7": "Sénolytique",
}


def _load_json_dict(path: Path) -> dict[str, dict]:
    """Load a JSON dict keyed by '<target_id>_<mol_id>' safely."""
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _load_audited_map() -> dict[str, dict]:
    """Load AI audit verdicts keyed by '<target_id>_<mol_id>'."""
    return _load_json_dict(AUDITED_PATH)


def build_site(conn: sqlite3.Connection | None = None) -> None:
    """Export docs/data.json, docs/site_data.js (zero-CORS), and docs/index.html."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    audited_map = _load_audited_map()
    gpu_md_map = _load_json_dict(GPU_MD_PATH)

    dossiers_inline: dict[str, str] = {}
    if DOSSIERS_DIR.exists():
        for dp in sorted(DOSSIERS_DIR.glob("*.md")):
            if dp.name.startswith("_"):
                continue
            try:
                dossiers_inline[dp.stem] = dp.read_text(encoding="utf-8", errors="replace")
            except Exception:
                pass
    dossier_count = len(dossiers_inline)

    prev_targets: dict[str, dict] = {}
    prev_poses: dict[str, str] = {}
    if conn is None and (DOCS_DIR / "data.json").exists():
        try:
            prev_payload = json.loads((DOCS_DIR / "data.json").read_text(encoding="utf-8"))
            prev_targets = {t["target_id"]: t for t in prev_payload.get("targets", [])}
            prev_poses = dict(prev_payload.get("poses", {}))
        except Exception:
            prev_targets = {}
            prev_poses = {}

    brief_progress: dict[str, dict] = {}
    brief_pearls_by_tid: dict[str, list[dict]] = {}
    brief_path = RESULTS_DIR / "daily_pearl_brief.json"
    if conn is None and brief_path.exists():
        try:
            brief_data = json.loads(brief_path.read_text(encoding="utf-8"))
            brief_progress = dict(brief_data.get("progress_by_target", {}))
            for bp in brief_data.get("unaudited_pearls", []):
                btid = bp.get("target_id")
                if btid:
                    brief_pearls_by_tid.setdefault(btid, []).append(bp)
        except Exception:
            pass

    close_conn = False
    if conn is None and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        close_conn = True

    targets_out = []
    receptors_inline = {}
    poses_inline = {}
    contrib_counts: dict[str, int] = {}

    def _apply_audit(row_dict: dict, row_id: str) -> None:
        audit_info = audited_map.get(row_id, {})
        row_dict["audit_verdict"] = audit_info.get("verdict")
        row_dict["audit_reason"] = audit_info.get("one_line_reason")
        row_dict["audit_dossier"] = audit_info.get("dossier_path")
        md_info = gpu_md_map.get(row_id, {})
        row_dict["md_verdict"] = md_info.get("verdict")
        row_dict["md_conformation"] = md_info.get("conformation")
        row_dict["md_rmsd_mean_A"] = md_info.get("rmsd_mean_A")
        row_dict["md_rmsd_std_A"] = md_info.get("rmsd_std_A")
        row_dict["md_persistence_pct"] = md_info.get("contact_persistence_pct")
        row_dict["md_platform"] = md_info.get("platform")
        row_dict["md_ps"] = md_info.get("duration_ps")
        row_dict["md_replicates"] = md_info.get("replicates")
        row_dict["md_total_ps"] = md_info.get("total_ps")
        row_dict["md_interaction_kcal"] = md_info.get("interaction_kcal")

    def _load_pose_for(row_id: str) -> None:
        if row_id in poses_inline:
            return
        pose_file = POSES_DIR / f"{row_id}.pdbqt"
        if pose_file.exists():
            poses_inline[row_id] = pose_file.read_text(encoding="utf-8", errors="replace")
        elif row_id in prev_poses and prev_poses[row_id]:
            poses_inline[row_id] = prev_poses[row_id]

    for t_dir in sorted(TARGETS_DIR.iterdir()):
        t_json = t_dir / "target.json"
        if not t_json.exists():
            continue
        meta = json.loads(t_json.read_text(encoding="utf-8"))
        tid = meta["target_id"]
        c0 = meta["conformations"][0]
        rec_pdb_src = ROOT_DIR / c0["receptor_pdb"]
        if rec_pdb_src.exists():
            rec_text = rec_pdb_src.read_text(encoding="utf-8", errors="replace")
            (POSES_DIR / f"{tid}_receptor.pdb").write_text(rec_text, encoding="utf-8")
            receptors_inline[tid] = rec_text

        docked_cnt = 0
        hits = []
        pearls = []
        if conn is not None:
            docked_cnt = conn.execute(
                "SELECT COUNT(*) FROM dock_results WHERE target_id=?", (tid,)
            ).fetchone()[0]
            pearl_rows = conn.execute(
                """SELECT pearl_id, mol_id, name, smiles, source, clinical_phase,
                          consensus_kcal, conf1_kcal, conf2_kcal, max_tanimoto, qed,
                          n_pocket_contacts, n_polar_contacts, contacted_residues, pose_path
                   FROM pearls WHERE target_id=? ORDER BY consensus_kcal ASC LIMIT 100""",
                (tid,),
            ).fetchall()
            for r in pearl_rows:
                pid = r[0]
                p_file = DOCS_DIR / r[14]
                if p_file.exists():
                    poses_inline[pid] = p_file.read_text(encoding="utf-8", errors="replace")
                row_p = {
                    "id": pid, "mol_id": r[1], "name": r[2], "smiles": r[3], "source": r[4],
                    "phase": r[5], "consensus_kcal": r[6], "conf1_kcal": r[7], "conf2_kcal": r[8],
                    "max_tanimoto": r[9], "qed": r[10], "contacts": r[11], "polar": r[12],
                    "residues": r[13], "status": "CANDIDAT_3D",
                }
                _apply_audit(row_p, pid)
                pearls.append(row_p)

            top_rows = conn.execute(
                """SELECT mol_id, name, smiles, source, clinical_phase,
                          COALESCE(consensus_kcal, stage1_kcal) AS score,
                          stage1_kcal, stage2_conf1_kcal, stage2_conf2_kcal,
                          max_tanimoto, qed, COALESCE(n_pocket_contacts, 0),
                          COALESCE(n_polar_contacts, 0), COALESCE(contacted_residues, ''), status
                   FROM dock_results
                   WHERE target_id=? AND stage1_kcal IS NOT NULL
                   ORDER BY COALESCE(consensus_kcal, stage1_kcal) ASC
                   LIMIT 15""",
                (tid,),
            ).fetchall()
            for r in top_rows:
                hid = f"{tid}_{r[0]}"
                pose_path = POSES_DIR / f"{hid}.pdbqt"
                if pose_path.exists():
                    poses_inline[hid] = pose_path.read_text(encoding="utf-8", errors="replace")
                row_h = {
                    "id": hid, "mol_id": r[0], "name": r[1], "smiles": r[2], "source": r[3],
                    "phase": r[4], "score_kcal": round(float(r[5]), 3),
                    "stage1_kcal": r[6], "conf1_kcal": r[7], "conf2_kcal": r[8],
                    "max_tanimoto": r[9], "qed": r[10], "contacts": r[11], "polar": r[12],
                    "residues": r[13], "status": r[14], "has_3d": hid in poses_inline,
                }
                _apply_audit(row_h, hid)
                hits.append(row_h)

        else:
            pt = prev_targets.get(tid, {})
            bp_info = brief_progress.get(tid, {})
            docked_cnt = max(int(pt.get("docked_count", 0)), int(bp_info.get("docked", 0)))
            pearls = [dict(p) for p in pt.get("pearls", [])]
            for p in pearls:
                _apply_audit(p, p["id"])
                _load_pose_for(p["id"])
            hits = [dict(h) for h in pt.get("top_hits", [])]
            for h in hits:
                _apply_audit(h, h["id"])
                _load_pose_for(h["id"])

            seen_brief = {p["id"] for p in pearls}
            for bp in brief_pearls_by_tid.get(tid, []):
                pid = bp.get("pearl_id") or f"{tid}_{bp.get('mol_id', '')}"
                if not pid or pid in seen_brief:
                    continue
                seen_brief.add(pid)
                _load_pose_for(pid)
                row_b = {
                    "id": pid, "mol_id": bp.get("mol_id", ""), "name": bp.get("name", pid),
                    "smiles": bp.get("smiles", ""), "source": bp.get("source", ""),
                    "phase": bp.get("clinical_phase", "-"), "consensus_kcal": bp.get("consensus_kcal"),
                    "conf1_kcal": bp.get("conf1_kcal"), "conf2_kcal": bp.get("conf2_kcal"),
                    "max_tanimoto": bp.get("max_tanimoto"), "qed": bp.get("qed"),
                    "contacts": bp.get("n_pocket_contacts"), "polar": bp.get("n_polar_contacts"),
                    "residues": bp.get("contacted_residues", ""), "status": "CANDIDAT_3D",
                }
                _apply_audit(row_b, pid)
                pearls.append(row_b)

        bench = {}
        b_path = t_dir / "benchmark.json"
        if b_path.exists():
            bench = json.loads(b_path.read_text(encoding="utf-8"))

        # Merge multi-machine GitHub submissions (e.g. from MacBook M1 / Desk)
        seen_ids = {p["id"] for p in pearls}
        if SUBMISSIONS_DIR.exists():
            for sp in sorted(SUBMISSIONS_DIR.glob(f"{tid}_*.json")):
                try:
                    sub = json.loads(sp.read_text(encoding="utf-8"))
                except Exception:
                    continue
                if sub.get("verdict") != "PASS_PEARL":
                    continue
                n_name = str(sub.get("node_name") or "").strip()
                if n_name:
                    contrib_counts[n_name] = contrib_counts.get(n_name, 0) + 1
                pid = sub.get("submission_id") or f"{tid}_{sub.get('mol_id', '')}"
                pose_text = sub.get("pose_pdbqt", "")
                if pose_text:
                    poses_inline[pid] = pose_text
                else:
                    _load_pose_for(pid)
                if pid in seen_ids:
                    continue
                seen_ids.add(pid)
                src_label = sub.get("source", "")
                if n_name:
                    src_label = f"{src_label} · {n_name}" if src_label else n_name
                row_sub = {
                    "id": pid, "mol_id": sub.get("mol_id", ""), "name": sub.get("name", pid),
                    "smiles": sub.get("smiles", ""), "source": src_label,
                    "phase": sub.get("clinical_phase", "-"), "consensus_kcal": sub.get("consensus_kcal"),
                    "conf1_kcal": sub.get("conf1_kcal"), "conf2_kcal": sub.get("conf2_kcal"),
                    "max_tanimoto": sub.get("max_tanimoto"), "qed": sub.get("qed"),
                    "contacts": sub.get("n_pocket_contacts"), "polar": sub.get("n_polar_contacts"),
                    "residues": sub.get("contacted_residues", ""), "status": "CANDIDAT_3D",
                }
                _apply_audit(row_sub, pid)
                pearls.append(row_sub)
        pearls.sort(key=lambda x: x.get("consensus_kcal") if x.get("consensus_kcal") is not None else 0.0)
        docked_cnt = max(docked_cnt, len(pearls))

        if pearls or hits:
            for conf in meta.get("conformations", []):
                cid = conf.get("pdb_id", "")
                c_pdb = ROOT_DIR / conf.get("receptor_pdb", "")
                if cid and c_pdb.exists():
                    receptors_inline[f"{tid}_{cid}"] = c_pdb.read_text(encoding="utf-8", errors="replace")

        targets_out.append({
            "target_id": tid,
            "name": meta["name"],
            "gene": meta["gene"],
            "pillar": meta.get("pillar") or DEFAULT_PILLARS.get(tid, "Longévité"),
            "uniprot": meta["uniprot"],
            "chembl_target_id": meta["chembl_target_id"],
            "aging_rationale": meta["aging_rationale"],
            "n_known_actives": meta["n_known_actives"],
            "benchmark_passed": meta.get("benchmark_passed", False),
            "auroc": meta.get("auroc"),
            "ef10": meta.get("ef10"),
            "pearl_cutoff": meta.get("pearl_affinity_cutoff"),
            "box": c0["box"],
            "conformations": [{"pdb_id": c["pdb_id"], "box": c["box"]} for c in meta.get("conformations", [])],
            "docked_count": docked_cnt,
            "benchmark": bench,
            "pearls": pearls,
            "top_hits": hits,
        })

    if close_conn and conn is not None:
        conn.close()

    total_docked = sum(t["docked_count"] for t in targets_out)
    total_pearls = sum(len(t["pearls"]) for t in targets_out)
    targets_validated = sum(1 for t in targets_out if t.get("benchmark_passed"))
    contributors_static = [
        {"node_name": k, "verified_submissions": v}
        for k, v in sorted(contrib_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    ]

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_docked": total_docked,
            "total_pearls": total_pearls,
            "total_gpu_validated": len(gpu_md_map),
            "total_audited": max(len(audited_map), dossier_count),
            "targets_validated": targets_validated,
            "targets_total": len(targets_out),
            "targets_active": len(targets_out),
        },
        "targets": targets_out,
        "receptors": receptors_inline,
        "poses": poses_inline,
        "dossiers": dossiers_inline,
        "contributors": contributors_static,
    }

    (DOCS_DIR / "data.json").write_text(json.dumps(payload), encoding="utf-8")
    (DOCS_DIR / "site_data.js").write_text("window.OAD_DATA = " + json.dumps(payload) + ";\n", encoding="utf-8")

    # Export lightweight unaudited PASS_PEARL queue balanced round-robin across validated targets
    unaudited_by_target: dict[str, list[dict]] = {}
    audited_counts_by_target: dict[str, int] = {}
    for t in targets_out:
        if not t.get("benchmark_passed"):
            continue
        tid = t["target_id"]
        audited_counts_by_target[tid] = sum(1 for p in t.get("pearls", []) if p["id"] in audited_map)
        t_list: list[dict] = []
        for p in t.get("pearls", []):
            if p["id"] in audited_map:
                continue
            t_list.append({
                "id": p["id"],
                "target_id": tid,
                "target_name": t["name"],
                "target_chembl_id": t["chembl_target_id"],
                "mol_id": p["mol_id"],
                "name": p["name"],
                "smiles": p["smiles"],
                "source": p["source"],
                "phase": p["phase"],
                "consensus_kcal": p["consensus_kcal"],
                "conf1_kcal": p["conf1_kcal"],
                "conf2_kcal": p["conf2_kcal"],
                "max_tanimoto": p["max_tanimoto"],
                "qed": p["qed"],
                "contacts": p["contacts"],
                "polar": p["polar"],
                "residues": p["residues"],
                "md_verdict": p.get("md_verdict"),
                "md_rmsd_mean_A": p.get("md_rmsd_mean_A"),
                "md_interaction_kcal": p.get("md_interaction_kcal"),
            })
        t_list.sort(
            key=lambda x: (
                0 if x.get("md_verdict") == "STABLE_BINDER" else (1 if x.get("md_verdict") else 2),
                0 if (x.get("polar") or 0) >= 2 else 1,
                float(x["consensus_kcal"]) if x.get("consensus_kcal") is not None else 0.0,
            )
        )
        if t_list:
            unaudited_by_target[tid] = t_list

    ordered_tids = sorted(unaudited_by_target.keys(), key=lambda tid: (audited_counts_by_target.get(tid, 0), tid))
    interleaved: list[dict] = []
    idx_per_t = {tid: 0 for tid in ordered_tids}
    while any(idx_per_t[tid] < len(unaudited_by_target[tid]) for tid in ordered_tids):
        for tid in ordered_tids:
            idx = idx_per_t[tid]
            if idx < len(unaudited_by_target[tid]):
                interleaved.append(unaudited_by_target[tid][idx])
                idx_per_t[tid] += 1

    desk_url, desk_key = get_desk_config()
    next_audits_payload = {
        "generated_at_utc": payload["generated_at_utc"],
        "total_unaudited": len(interleaved),
        "desk_url": desk_url,
        "desk_key": desk_key,
        "endpoints": {
            "claim_audit": f"{desk_url}/rest/v1/rpc/oad_claim_audit",
            "submit_audit": f"{desk_url}/rest/v1/rpc/oad_submit_audit",
            "heartbeat": f"{desk_url}/rest/v1/rpc/oad_heartbeat",
        },
        "candidates": interleaved[:40],
    }
    (DOCS_DIR / "next_audits.json").write_text(json.dumps(next_audits_payload, indent=2), encoding="utf-8")

    write_index_html()


def write_index_html() -> None:
    """Render docs/index.html with embedded Supabase Desk configuration."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    desk_url, desk_key = get_desk_config()
    html = (
        _INDEX_HTML
        .replace("__OAD_DESK_URL__", json.dumps(desk_url))
        .replace("__OAD_DESK_KEY__", json.dumps(desk_key))
    )
    (DOCS_DIR / "index.html").write_text(html, encoding="utf-8")


_INDEX_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OpenAgingLab — Solve Aging Together (Open AI + GPU + CPU Drug Discovery)</title>
  <meta name="description" content="Open, distributed anti-aging molecule discovery: lend idle CPU (AutoDock Vina 3D screening), GPU (310 K OpenMM molecular dynamics), or AI Agents (scientific audit &amp; de novo design)." />
  <link rel="canonical" href="https://openaginglab.org/" />
  <meta property="og:url" content="https://openaginglab.org/" />
  <meta property="og:title" content="OpenAgingLab — Distributed AI, GPU &amp; CPU Anti-Aging Discovery" />
  <meta property="og:description" content="Lend your AI agent (0 install), GPU, or CPU in 10 seconds to discover and validate anti-aging molecules in open science." />
  <meta property="og:type" content="website" />
  <meta name="twitter:card" content="summary_large_image" />
  <script src="https://3Dmol.org/build/3Dmol-min.js"></script>
  <script src="site_data.js"></script>
  <style>
    :root { --bg:#0b1020; --card:#131a2e; --border:#253154; --text:#e8eefc; --muted:#95a4c9; --accent:#38bdf8; --ok:#22c55e; --warn:#f59e0b; }
    * { box-sizing:border-box; font-family:Inter,system-ui,-apple-system,sans-serif; }
    html, body { margin:0; background:var(--bg); color:var(--text); overflow-x:clip; -webkit-tap-highlight-color:rgba(56,189,248,.18); }
    .h-scroll { width:100%; overflow-x:auto; -webkit-overflow-scrolling:touch; }
    header { padding:20px 28px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; }
    h1 { margin:0; font-size:20px; letter-spacing:-0.02em; }
    .sub { color:var(--muted); font-size:13px; margin-top:4px; }
    .sub-mini { color:var(--muted); font-size:11.5px; margin-top:4px; }
    .wrap { max-width:1380px; margin:0 auto; padding:20px 24px; }
    .disclaimer { background:#182038; border:1px solid #854d0e; border-left:4px solid #f59e0b; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:12.5px; line-height:1.5; color:#e2e8f0; display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
    .header-right { display:flex; align-items:center; gap:10px; flex-wrap:wrap; }
    .live-pill { display:inline-flex; align-items:center; gap:8px; background:#0f1d32; border:1px solid #1e4d3b; color:#d1fae5; border-radius:999px; padding:6px 13px; font-size:12.5px; font-weight:600; cursor:pointer; transition:border-color .15s, background .15s; }
    .live-pill:hover { border-color:#34d399; background:#132742; }
    .lb-pill { display:inline-flex; align-items:center; gap:6px; background:#131a2e; border:1px solid var(--border); color:#e2e8f0; border-radius:999px; padding:6px 12px; font-size:12.5px; font-weight:600; cursor:pointer; }
    .lb-pill:hover { border-color:var(--accent); color:var(--accent); }
    .lang-toggle { display:inline-flex; background:#0b1122; border:1px solid var(--border); border-radius:999px; padding:2px; gap:2px; }
    .lang-btn { background:transparent; border:0; color:var(--muted); border-radius:999px; padding:4px 9px; font-size:11.5px; font-weight:700; cursor:pointer; }
    .lang-btn.active { background:#182b4d; color:#e0f2fe; }
    .finalists-panel { background:linear-gradient(180deg,#131c34 0%,#10172b 100%); border:1px solid #2b4475; border-radius:12px; padding:16px; margin-bottom:16px; }
    .finalists-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(245px,1fr)); gap:12px; margin-top:12px; }
    .fin-card { background:#0b1122; border:1px solid var(--border); border-radius:10px; padding:13px; display:flex; flex-direction:column; gap:8px; min-width:0; }
    .fin-top { display:flex; justify-content:space-between; align-items:flex-start; gap:8px; }
    .fin-title { font-size:14px; font-weight:700; color:#f1f5f9; overflow-wrap:anywhere; }
    .fin-role { font-size:10.5px; font-weight:700; padding:2px 7px; border-radius:999px; background:#1e293b; color:#93c5fd; white-space:nowrap; }
    .fin-role.ai { background:#312e81; color:#c7d2fe; }
    .fin-role.drug { background:#064e3b; color:#6ee7b7; }
    .fin-desc { font-size:12px; color:var(--muted); line-height:1.45; }
    .fin-metrics { display:flex; flex-wrap:wrap; gap:5px; }
    .fin-chip { font-size:11px; padding:2px 7px; border-radius:6px; background:#131c34; border:1px solid #243356; color:#cbd5e1; font-variant-numeric:tabular-nums; }
    .fin-chip.ok { border-color:#1e5c3a; color:#86efac; }
    .fin-steps { font-size:11px; color:#94a3b8; display:flex; flex-wrap:wrap; gap:8px; }
    .fin-actions { display:flex; flex-wrap:wrap; gap:6px; margin-top:auto; padding-top:4px; }
    .fin-actions .btn-mini { margin-left:0; }
    .live-dot { width:8px; height:8px; border-radius:50%; background:#22c55e; box-shadow:0 0 0 0 rgba(34,197,94,.7); animation:oadPulse 2s infinite; flex-shrink:0; }
    .live-dot.idle { background:#64748b; animation:none; box-shadow:none; }
    @keyframes oadPulse { 0%{box-shadow:0 0 0 0 rgba(34,197,94,.65)} 70%{box-shadow:0 0 0 7px rgba(34,197,94,0)} 100%{box-shadow:0 0 0 0 rgba(34,197,94,0)} }
    .live-panel { background:var(--card); border:1px solid #2b3d6b; border-radius:10px; padding:14px 16px; margin-bottom:16px; display:none; }
    .live-panel.open { display:block; }
    .live-panel-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; gap:8px; flex-wrap:wrap; }
    .join-box { background:#10182e; border:1px solid #2b3d6b; border-radius:10px; padding:14px 16px; margin-bottom:16px; }
    .join-top { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:10px; }
    .join-tabs { display:flex; gap:6px; flex-wrap:wrap; align-items:center; }
    .join-tab { background:#0b1122; border:1px solid var(--border); color:var(--muted); border-radius:8px; padding:6px 11px; font-size:12px; font-weight:600; cursor:pointer; }
    .join-tab.active { background:#182b4d; border-color:var(--accent); color:#e0f2fe; }
    .join-tab.soon { opacity:.55; cursor:default; }
    .join-row { display:flex; flex-wrap:wrap; gap:10px; align-items:center; }
    .join-cmd { background:#060913; border:1px solid var(--border); border-radius:8px; padding:9px 12px; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:12px; color:#7dd3fc; flex:1; min-width:220px; white-space:pre-wrap; overflow-wrap:anywhere; word-break:break-word; }
    .join-note { color:var(--muted); font-size:12px; margin-top:8px; }
    .handle-row { display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-top:8px; }
    .handle-input { background:#060913; border:1px solid var(--border); color:var(--text); border-radius:7px; padding:6px 10px; font-size:12px; min-width:240px; flex:0 1 300px; }
    .handle-input:focus { outline:none; border-color:var(--accent); }
    .os-switch { background:none; border:0; color:var(--accent); cursor:pointer; font-size:12px; font-weight:600; padding:0; text-decoration:underline; }
    .gh-handle { color:var(--accent); text-decoration:none; font-weight:700; }
    .gh-handle:hover { text-decoration:underline; }
    .btn-copy { background:#1e3a5f; border:1px solid var(--accent); color:#e0f2fe; border-radius:8px; padding:8px 14px; font-size:12px; font-weight:600; cursor:pointer; }
    .btn-copy:hover { background:#254b7a; }
    .btn-mini { background:#172544; border:1px solid #355188; color:#bae6fd; border-radius:6px; padding:3px 8px; font-size:11px; font-weight:600; cursor:pointer; margin-left:4px; vertical-align:middle; }
    .btn-mini:hover { background:#1e3a5f; border-color:var(--accent); }
    .join-link { color:var(--accent); font-size:12px; text-decoration:none; font-weight:600; }
    .mode-badge { display:inline-block; padding:2px 7px; border-radius:6px; font-size:11px; font-weight:700; text-transform:uppercase; }
    .mode-cpu { background:#1e3a5f; color:#7dd3fc; }
    .mode-agent { background:#312e81; color:#c7d2fe; }
    .mode-gpu { background:#14532d; color:#86efac; }
    .ladder { display:inline-flex; gap:6px; align-items:center; flex-wrap:wrap; }
    .step-chip { background:#0f1629; border:1px solid var(--border); border-radius:6px; padding:2px 8px; font-size:11px; font-weight:600; color:#cbd5e1; }
    .stats { display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:12px; margin-bottom:20px; }
    .stat { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px 16px; }
    .stat .k { color:var(--muted); font-size:12px; text-transform:uppercase; }
    .stat .v { font-size:24px; font-weight:700; margin-top:4px; color:var(--accent); }
    .tabs { display:flex; gap:8px; margin-bottom:16px; flex-wrap:wrap; }
    .tab { background:var(--card); border:1px solid var(--border); color:var(--text); padding:9px 14px; border-radius:8px; cursor:pointer; font-weight:600; font-size:13px; }
    .tab.active { border-color:var(--accent); background:#182442; color:var(--accent); }
    .grid { display:grid; grid-template-columns: 1.15fr 0.85fr; gap:16px; align-items:start; }
    @media (max-width: 1000px) { .grid { grid-template-columns: 1fr; } }
    .panel { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; min-width:0; }
    .viewer-panel { position:sticky; top:16px; }
    @media (max-width: 1000px) { .viewer-panel { position:static; } }
    .panel h2 { margin:0 0 10px; font-size:16px; }
    .rationale { color:var(--muted); font-size:13px; line-height:1.45; margin-bottom:12px; }
    .badges { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px; }
    .badge { font-size:12px; padding:4px 9px; border-radius:999px; border:1px solid var(--border); background:#0f1629; }
    .badge.ok { border-color:#1e5c3a; color:#4ade80; }
    .badge.warn { border-color:#92400e; color:#fbbf24; }
    .filter-bar { display:flex; flex-wrap:wrap; gap:6px; align-items:center; justify-content:space-between; margin-bottom:10px; }
    .filter-chips { display:flex; gap:6px; flex-wrap:wrap; }
    .f-chip { background:#0b1122; border:1px solid var(--border); color:var(--muted); border-radius:7px; padding:5px 10px; font-size:11.5px; font-weight:600; cursor:pointer; }
    .f-chip.active { background:#182b4d; border-color:var(--accent); color:#e0f2fe; }
    .f-count { opacity:.75; font-size:10.5px; margin-left:3px; font-variant-numeric:tabular-nums; }
    .search-input { background:#060913; border:1px solid var(--border); color:var(--text); border-radius:7px; padding:5px 10px; font-size:12px; min-width:215px; flex:0 1 240px; }
    .search-input:focus { outline:none; border-color:var(--accent); }
    .table-wrap { max-height:480px; overflow-y:auto; overflow-x:hidden; border:1px solid var(--border); border-radius:10px; background:#0c1222; scrollbar-width:thin; scrollbar-color:#293b63 #0b1122; }
    .table-wrap table { width:100%; table-layout:fixed; border-collapse:collapse; font-size:12.5px; }
    .table-wrap thead th { position:sticky; top:0; background:#10182b; z-index:2; border-bottom:1px solid #2a395c; padding:8px 6px; font-size:11.5px; white-space:nowrap; }
    .table-wrap th.col-mol { width:25%; }
    .table-wrap th.col-phase { width:9%; }
    .table-wrap th.col-score { width:11%; }
    .table-wrap th.col-tanim { width:10%; }
    .table-wrap th.col-qed { width:8%; }
    .table-wrap th.col-status { width:37%; }
    .table-wrap tbody td { padding:7px 6px; border-bottom:1px solid #1b243b; vertical-align:middle; overflow-wrap:anywhere; }
    .table-wrap tbody tr:last-child td { border-bottom:0; }
    .num-col { font-variant-numeric:tabular-nums; white-space:nowrap; }
    .mol-name { font-weight:700; white-space:normal; overflow-wrap:anywhere; line-height:1.25; display:block; color:var(--text); }
    .mol-sub { display:block; color:#7c8db5; font-size:11px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:100%; margin-top:2px; }
    .status-cell { display:flex; flex-wrap:wrap; gap:4px; align-items:center; }
    .status-cell .pill { white-space:normal; line-height:1.25; max-width:100%; overflow-wrap:anywhere; font-size:10.5px; padding:2px 6px; }
    .status-cell .pill.md-ok, .status-cell .pill.md-warn, .status-cell .pill.md-bad, .status-cell .btn-mini { margin-left:0; }
    .table-footer { display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; margin-top:10px; padding-top:8px; border-top:1px solid var(--border); font-size:12px; color:var(--muted); }
    .pager { display:flex; gap:6px; align-items:center; flex-wrap:wrap; }
    .pager-btn { background:#0b1122; border:1px solid var(--border); color:var(--text); border-radius:7px; padding:4px 10px; font-size:11.5px; font-weight:600; cursor:pointer; }
    .pager-btn:hover:not(:disabled) { border-color:var(--accent); background:#182b4d; }
    .pager-btn:disabled { opacity:.4; cursor:not-allowed; }
    .pager-btn.active { background:#182b4d; border-color:var(--accent); color:#e0f2fe; }
    .pager-sep { width:1px; height:16px; background:var(--border); margin:0 2px; }
    table { width:100%; border-collapse:collapse; font-size:12.5px; }
    th, td { text-align:left; padding:8px 6px; border-bottom:1px solid var(--border); overflow-wrap:anywhere; }
    th { color:var(--muted); font-weight:600; }
    tr.clickable { cursor:pointer; }
    tr.clickable:hover { background:#1a2440; }
    tr.selected { background:#1f2e54; }
    .pill { display:inline-block; padding:2px 7px; border-radius:6px; font-size:11px; font-weight:600; white-space:nowrap; }
    .pill.audit-ok { background:#14532d; color:#86efac; border:1px solid #22c55e; }
    .pill.audit-rej { background:#451a1a; color:#fca5a5; border:1px solid #991b1b; }
    .pill.audit-other { background:#1e3a8a; color:#bfdbfe; }
    .pill.cand3d { background:#064e3b; color:#6ee7b7; }
    .pill.hit { background:#1e3a5f; color:#7dd3fc; }
    .pill.fail { background:#451a03; color:#fcd34d; }
    .pill.s1 { background:#1e293b; color:#cbd5e1; }
    #viewer3d { width:100%; height:460px; position:relative; border-radius:10px; overflow:hidden; border:1px solid var(--border); background:#060913; }
    .pose-meta { margin-top:10px; font-size:12px; color:var(--muted); line-height:1.55; word-break:break-word; }
    .pose-actions { display:flex; gap:8px; flex-wrap:wrap; margin-top:8px; }
    code { background:#0b1122; padding:2px 5px; border-radius:4px; font-size:11.5px; color:#93c5fd; }
    .lb-panel { margin-top:18px; }
    .wetlab-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:12px; margin-top:10px; }
    .wetlab-tier { background:#0c1324; border:1px solid var(--border); border-radius:10px; padding:12px 14px; }
    .wetlab-price { font-size:18px; font-weight:700; color:#4ade80; margin-bottom:4px; }
    .pill.md-ok { background:#064e3b; color:#6ee7b7; border:1px solid #10b981; margin-left:4px; }
    .pill.md-warn { background:#451a03; color:#fcd34d; border:1px solid #f59e0b; margin-left:4px; }
    .pill.md-bad { background:#451a1a; color:#fca5a5; border:1px solid #991b1b; margin-left:4px; }
    .pillar-tag { font-size:10.5px; color:#7dd3fc; opacity:.85; font-weight:600; margin-right:4px; }
    .modal-backdrop { position:fixed; inset:0; background:rgba(4,7,16,.78); display:none; align-items:center; justify-content:center; padding:20px; z-index:999; }
    .modal-backdrop.open { display:flex; }
    .modal-card { background:var(--card); border:1px solid #355188; border-radius:14px; max-width:860px; width:100%; max-height:85vh; display:flex; flex-direction:column; box-shadow:0 20px 60px rgba(0,0,0,.6); }
    .modal-head { padding:14px 18px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; gap:10px; }
    .modal-close { background:#1e293b; border:1px solid var(--border); color:var(--text); border-radius:8px; padding:5px 10px; font-size:14px; cursor:pointer; }
    .modal-body { padding:18px 22px; overflow-y:auto; font-size:13.5px; line-height:1.6; color:#dbeafe; }
    .modal-body h1, .modal-body h2, .modal-body h3 { color:#7dd3fc; margin:14px 0 8px; }
    .modal-body hr { border:0; border-top:1px solid var(--border); margin:14px 0; }
    .modal-body ul { padding-left:20px; margin:6px 0; }
    .modal-body a { color:var(--accent); }
    .modal-body table { margin:10px 0; background:#0b1122; border-radius:8px; overflow:hidden; }
    @media (max-width: 780px) {
      .col-hide-md { display:none; }
      .table-wrap th.col-mol { width:38%; }
      .table-wrap th.col-score { width:17%; }
      .table-wrap th.col-status { width:45%; }
    }
    @media (max-width: 720px) {
      header { padding:14px; gap:10px; }
      h1 { font-size:17px; line-height:1.25; }
      .sub { font-size:12px; }
      .wrap { padding:12px; }
      .panel { padding:12px; border-radius:10px; }
      .header-right { width:100%; gap:8px; }
      #updatedAt { width:100%; font-size:11px; }
      .disclaimer { padding:10px 12px; font-size:12px; }
      .join-tabs, .tabs, .filter-chips { flex-wrap:wrap; overflow-x:visible; gap:6px; max-width:100%; }
      .join-tab, .join-link, .tab, .f-chip { flex-shrink:0; min-height:34px; padding:6px 9px; font-size:11.5px; }
      .join-row { flex-direction:column; align-items:stretch; }
      .join-cmd { min-width:0; width:100%; font-size:11.5px; }
      .handle-input { min-width:0; width:100%; flex:1 1 100%; font-size:16px; padding:8px 11px; }
      .btn-copy, #wetlabSection .btn-copy { width:100%; text-align:center; min-height:40px; }
      .stats { grid-template-columns:repeat(2, minmax(0, 1fr)); gap:8px; margin-bottom:14px; }
      .stat { padding:10px 12px; }
      .stat .k { font-size:10.5px; }
      .stat .v { font-size:20px; }
      .stat:last-child:nth-child(odd) { grid-column:1 / -1; }
      .filter-bar { flex-direction:column; align-items:stretch; gap:8px; }
      .search-input { min-width:0; width:100%; flex:1 1 auto; font-size:16px; padding:8px 11px; }
      .table-wrap { max-height:380px; }
      .mol-sub { max-width:100%; white-space:normal; }
      .finalists-grid { grid-template-columns:1fr; }
      .table-wrap tbody td, .table-wrap thead th { padding:6px 4px; font-size:12px; }
      .btn-mini { padding:4px 8px; font-size:11px; }
      .pager-btn { min-height:34px; padding:5px 10px; }
      #viewer3d { height:300px; }
      .wetlab-grid { grid-template-columns:1fr; }
      .modal-backdrop { padding:8px; }
      .modal-card { max-height:92dvh; border-radius:12px; }
      .modal-head { padding:12px 14px; }
      .modal-body { padding:14px; font-size:13px; overflow-wrap:anywhere; }
      .modal-body table { font-size:11.5px; }
      .modal-close { min-width:36px; min-height:36px; }
    }
  </style>
</head>
<body>
  <header>
    <div>
      <h1 data-i18n="siteTitle">OpenAgingLab — Solve Aging Together</h1>
      <div class="sub" data-i18n="siteSub">Open distributed anti-aging discovery · CPU (3D screening) · GPU (37 °C molecular dynamics) · AI Agents (audit &amp; de novo design)</div>
    </div>
    <div class="header-right">
      <div class="lang-toggle" id="langToggle" role="group" aria-label="Language">
        <button type="button" class="lang-btn" data-lang="en" onclick="setLang('en')">EN</button>
        <button type="button" class="lang-btn" data-lang="fr" onclick="setLang('fr')">FR</button>
      </div>
      <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()" data-i18n-title="livePillTitle" title="View live active contributors">
        <span class="live-dot idle" id="liveDot"></span>
        <span id="livePillText">Connecting to Desk…</span>
      </button>
      <button type="button" class="lb-pill" onclick="scrollToLeaderboard()" data-i18n="lbBtn">🏆 Leaderboard</button>
      <div class="sub" id="updatedAt"></div>
    </div>
  </header>
  <div class="wrap">
    <div class="live-panel" id="liveNodesPanel">
      <div class="live-panel-head">
        <strong style="font-size:13.5px" data-i18n="liveHead">Active contributors (last 20 min)</strong>
        <span class="sub" id="livePanelSummary"></span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th data-i18n="colContrib">Contributor</th>
              <th data-i18n="colMode">Mode</th>
              <th class="col-hide-md" data-i18n="colMachine">Machine / Model</th>
              <th data-i18n="colWork">Target &amp; Shard</th>
              <th class="col-hide-md" data-i18n="colSession">Session dockings</th>
              <th data-i18n="colLastSeen">Last signal</th>
            </tr>
          </thead>
          <tbody id="liveNodesBody"></tbody>
        </table>
      </div>
    </div>
    <div class="disclaimer">
      <span data-i18n-html="disclaimerLead"><strong>⚠️ <em>In silico</em> hypotheses only</strong> — 3D scores are physical predictions, not proof of efficacy. 4-step open pipeline:</span>
      <span class="ladder">
        <span class="step-chip" data-i18n="step1">1. 💻 CPU · 3D Hit</span> →
        <span class="step-chip" data-i18n="step2">2. 🎮 GPU · 37 °C Stability (MD)</span> →
        <span class="step-chip" data-i18n="step3">3. 🤖 AI Agent · Audit &amp; Design</span> →
        <span class="step-chip" data-i18n="step4">4. 🧪 Wet-Lab · IC50 Assay</span>
      </span>
    </div>
    <div class="join-box">
      <div class="join-top">
        <div style="font-size:13px;font-weight:600;color:#e2e8f0" data-i18n="joinHead">⚡ Join in 10 seconds — 100% anonymous by default:</div>
        <div class="join-tabs">
          <button type="button" class="join-tab active" data-join="agent" onclick="setJoinMode('agent')" data-i18n="tabAgent">🤖 Via my AI (Recommended)</button>
          <button type="button" class="join-tab" data-join="pc" onclick="setJoinMode('pc')" data-i18n="tabPc">⚡ Direct Terminal Command</button>
          <a class="join-link" href="join.txt" target="_blank" style="margin-left:6px" data-i18n="guideLink">Guide (join.txt)</a>
        </div>
      </div>
      <div class="join-row">
        <div class="join-cmd" id="joinCmd"></div>
        <button type="button" class="btn-copy" id="copyBtn" onclick="copyJoinCmd()">Copy for my AI</button>
      </div>
      <div class="handle-row">
        <input type="text" class="handle-input" id="joinHandle" maxlength="32" data-i18n-placeholder="handlePlaceholder" placeholder="🏆 Handle or @GitHub for leaderboard points (optional)" oninput="renderJoinBox()" />
        <span class="sub-mini" id="osSwitchWrap" style="margin-top:0"></span>
      </div>
      <div class="join-note" id="joinNote"></div>
    </div>
    <div class="stats" id="summaryStats"></div>
    <div class="finalists-panel" id="finalistsSection">
      <div class="live-panel-head" style="margin-bottom:4px">
        <h2 style="margin:0;font-size:16px" data-i18n="finTitle">🏆 Top Finalists — Ready for Independent Lab Validation (15-PGDH)</h2>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <a class="btn-mini" href="https://colab.research.google.com/github/MrZaow/open-aging-dock/blob/main/notebooks/boltz2_level3b_15pgdh.ipynb" target="_blank" rel="noopener noreferrer" style="text-decoration:none;margin-left:0" data-i18n="finColab">🧪 Boltz-2 Colab (Level 3B)</a>
          <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md" target="_blank" rel="noopener noreferrer" style="text-decoration:none;margin-left:0" data-i18n="finReport">📊 Level-3A Report</a>
        </div>
      </div>
      <div class="sub" style="margin-top:0" data-i18n="finSub">Passed multi-conformation Vina docking, 310 K RTX 3060 Molecular Dynamics, literature/ChEMBL AI audit, and pH 7.4 / hERG / BBB pre-wet-lab checks.</div>
      <div class="finalists-grid" id="finalistsGrid"></div>
    </div>
    <div class="tabs" id="targetTabs"></div>
    <div class="grid">
      <div class="panel">
        <h2 id="targetTitle"></h2>
        <div class="rationale" id="targetRationale"></div>
        <div class="badges" id="targetBadges"></div>
        <div class="filter-bar">
          <div class="filter-chips" id="filterChips">
            <button type="button" class="f-chip active" data-filter="all" onclick="setFilter('all')"><span data-i18n="fAll">All</span> <span class="f-count" id="fc-all"></span></button>
            <button type="button" class="f-chip" data-filter="gpu" onclick="setFilter('gpu')"><span data-i18n="fGpu">🎮 GPU Validated</span> <span class="f-count" id="fc-gpu"></span></button>
            <button type="button" class="f-chip" data-filter="audited" onclick="setFilter('audited')"><span data-i18n="fAudited">AI Audited</span> <span class="f-count" id="fc-audited"></span></button>
            <button type="button" class="f-chip" data-filter="ai" onclick="setFilter('ai')"><span data-i18n="fAi">🤖 AI Design</span> <span class="f-count" id="fc-ai"></span></button>
            <button type="button" class="f-chip" data-filter="broadhub" onclick="setFilter('broadhub')"><span data-i18n="fDrugs">Drugs</span> <span class="f-count" id="fc-broadhub"></span></button>
            <button type="button" class="f-chip" data-filter="chembl" onclick="setFilter('chembl')"><span data-i18n="fCatalog">Catalog</span> <span class="f-count" id="fc-chembl"></span></button>
          </div>
          <input type="search" class="search-input" id="molSearch" data-i18n-placeholder="searchPlaceholder" placeholder="Search molecule or source…" oninput="onSearchInput()" />
        </div>
        <div class="table-wrap" id="hitsTableWrap">
          <table>
            <thead>
              <tr>
                <th class="col-mol" data-i18n="colMol">Molecule</th>
                <th class="col-phase col-hide-md" data-i18n="colPhase">Phase</th>
                <th class="col-score" title="Consensus Vina affinity (kcal/mol)" data-i18n="colScore">Score</th>
                <th class="col-tanim col-hide-md" title="Max Tanimoto vs known ChEMBL actives" data-i18n="colTanim">Tanim.</th>
                <th class="col-qed col-hide-md">QED</th>
                <th class="col-status" data-i18n="colStatus">Status</th>
              </tr>
            </thead>
            <tbody id="hitsBody"></tbody>
          </table>
        </div>
        <div class="table-footer" id="tableFooter">
          <span id="tableSummary"></span>
          <div class="pager" id="tablePager"></div>
        </div>
      </div>
      <div class="panel viewer-panel" id="viewerPanel">
        <h2 data-i18n="viewerTitle">3D Catalytic Pocket Viewer</h2>
        <div id="viewer3d"></div>
        <div class="pose-meta" id="poseMeta" data-i18n="posePlaceholder">Click any molecule with a 3D pose to inspect it in the binding pocket.</div>
      </div>
    </div>
    <div class="panel lb-panel" id="wetlabSection">
      <div class="live-panel-head">
        <h2 style="margin:0" data-i18n="wetlabTitle">🧪 Fund Real Wet-Lab Assays (Open-Science Sponsors)</h2>
        <a class="btn-copy" href="https://github.com/MrZaow/open-aging-dock/issues/new?title=Sponsoring+Wet-Lab" target="_blank" rel="noopener noreferrer" style="text-decoration:none" data-i18n="wetlabCta">+ Sponsor a Lab Assay →</a>
      </div>
      <div class="sub" style="margin-top:0" data-i18n="wetlabSub">100% of data, 3D poses, and experimental outcomes (positive or negative) are published open-source. Zero supplement sales: sponsors directly fund independent CRO testing.</div>
      <div class="wetlab-grid">
        <div class="wetlab-tier">
          <div class="wetlab-price" data-i18n="wl1Price">~€200 · Longevity Sponsor</div>
          <div style="font-size:12.5px;color:var(--text);font-weight:600" data-i18n-html="wl1Title">1 automated assay in <em>C. elegans</em></div>
          <div class="sub-mini" data-i18n="wl1Desc">Whole-organism lifespan measurement for 1 priority hit + sponsor recognition on the observatory.</div>
        </div>
        <div class="wetlab-tier">
          <div class="wetlab-price" data-i18n="wl2Price">~€1,200 · Enzymology CRO Sponsor</div>
          <div style="font-size:12.5px;color:var(--text);font-weight:600" data-i18n-html="wl2Title">1 human recombinant <em>IC50</em> curve (8-point)</div>
          <div class="sub-mini" data-i18n-html="wl2Desc">Independent biochemical validation (e.g. recombinant 15-PGDH on <code>AI_PERI_08</code>, <code>filgotinib</code>, or <code>losmapimod</code>) + published raw invoice &amp; data.</div>
        </div>
      </div>
    </div>
    <div class="panel lb-panel" id="leaderboardSection">
      <div class="live-panel-head">
        <h2 style="margin:0" data-i18n="lbTitle">🏆 Contributor Leaderboard (Live + Verified)</h2>
        <span class="sub" id="lbSummary">Loading leaderboard…</span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th data-i18n="colContrib">Contributor</th>
              <th data-i18n="colMode">Mode</th>
              <th class="col-hide-md" data-i18n="colCores">Machine / Cores</th>
              <th data-i18n="colContribs">Contributions (CPU · GPU · AI)</th>
              <th data-i18n="colPoints">Points</th>
              <th class="col-hide-md" data-i18n="colLastSeen">Last signal</th>
            </tr>
          </thead>
          <tbody id="leaderboardBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="modal-backdrop" id="dossierModal" onclick="if(event.target===this) closeDossier()">
    <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="dossierTitle">
      <div class="modal-head">
        <strong id="dossierTitle" style="font-size:15px">AI Audit Dossier</strong>
        <button type="button" class="modal-close" onclick="closeDossier()" aria-label="Close">✕</button>
      </div>
      <div class="modal-body" id="dossierBody"></div>
    </div>
  </div>

<script>
const DATA = window.OAD_DATA;
const OAD_DESK_URL = __OAD_DESK_URL__;
const OAD_DESK_KEY = __OAD_DESK_KEY__;
let activeTargetIdx = 0;
let activeJoinMode = "agent";
let detectedOs = /Windows/i.test(navigator.userAgent || "") ? "win" : "unix";
let activeLang = (() => {
  try {
    const saved = localStorage.getItem("oad_lang");
    if (saved === "en" || saved === "fr") return saved;
  } catch (_e) {}
  return /^fr/i.test(navigator.language || "") ? "fr" : "en";
})();
let activeFilter = "all";
let currentPage = 1;
let pageSize = 15;
let selectedPoseId = "";
let viewer = null;
let lastLeaderboard = null;
let lastLiveStatus = null;

const I18N = {
  en: {
    siteTitle: "OpenAgingLab — Solve Aging Together",
    siteSub: "Open distributed anti-aging discovery · CPU (3D screening) · GPU (37 °C molecular dynamics) · AI Agents (audit & de novo design)",
    livePillTitle: "View live active contributors",
    lbBtn: "🏆 Leaderboard",
    liveHead: "Active contributors (last 20 min)",
    colContrib: "Contributor",
    colMode: "Mode",
    colMachine: "Machine / Model",
    colWork: "Target & Shard",
    colSession: "Session dockings",
    colLastSeen: "Last signal",
    colCores: "Machine / Cores",
    colContribs: "Contributions (CPU · GPU · AI)",
    colPoints: "Points",
    disclaimerLead: "<strong>⚠️ <em>In silico</em> hypotheses only</strong> — 3D scores are physical predictions, not proof of efficacy. 4-step open pipeline:",
    step1: "1. 💻 CPU · 3D Hit",
    step2: "2. 🎮 GPU · 37 °C Stability (MD)",
    step3: "3. 🤖 AI Agent · Audit & Design",
    step4: "4. 🧪 Wet-Lab · IC50 Assay",
    joinHead: "⚡ Join in 10 seconds — 100% anonymous by default:",
    tabAgent: "🤖 Via my AI (Recommended)",
    tabPc: "⚡ Direct Terminal Command",
    guideLink: "Guide (join.txt)",
    handlePlaceholder: "🏆 Handle or @GitHub for leaderboard points (optional)",
    finTitle: "🏆 Top Finalists — Ready for Independent Lab Validation (15-PGDH)",
    finColab: "🧪 Boltz-2 Colab (Level 3B)",
    finReport: "📊 Level-3A Report",
    finSub: "Passed multi-conformation Vina docking, 310 K RTX 3060 Molecular Dynamics, literature/ChEMBL AI audit, and pH 7.4 / hERG / BBB pre-wet-lab checks.",
    fAll: "All",
    fGpu: "🎮 GPU Validated",
    fAudited: "AI Audited",
    fAi: "🤖 AI Design",
    fDrugs: "Drugs",
    fCatalog: "Catalog",
    searchPlaceholder: "Search molecule or source…",
    colMol: "Molecule",
    colPhase: "Phase",
    colScore: "Score",
    colTanim: "Tanim.",
    colStatus: "Status",
    viewerTitle: "3D Catalytic Pocket Viewer",
    posePlaceholder: "Click any molecule with a 3D pose to inspect it in the binding pocket.",
    wetlabTitle: "🧪 Fund Real Wet-Lab Assays (Open-Science Sponsors)",
    wetlabCta: "+ Sponsor a Lab Assay →",
    wetlabSub: "100% of data, 3D poses, and experimental outcomes (positive or negative) are published open-source. Zero supplement sales: sponsors directly fund independent CRO testing.",
    wl1Price: "~€200 · Longevity Sponsor",
    wl1Title: "1 automated assay in <em>C. elegans</em>",
    wl1Desc: "Whole-organism lifespan measurement for 1 priority hit + sponsor recognition on the observatory.",
    wl2Price: "~€1,200 · Enzymology CRO Sponsor",
    wl2Title: "1 human recombinant <em>IC50</em> curve (8-point)",
    wl2Desc: "Independent biochemical validation (e.g. recombinant 15-PGDH on <code>AI_PERI_08</code>, <code>filgotinib</code>, or <code>losmapimod</code>) + published raw invoice &amp; data.",
    lbTitle: "🏆 Contributor Leaderboard (Live + Verified)",
    btnAgent: "Copy for my AI",
    noteAgent: "Paste into Claude Code, Antigravity, Codex, Cursor, ChatGPT, or Gemini: your AI handles everything (0-install HTTP audits, or safe CPU/GPU setup after asking you).",
    btnWin: "Copy (Windows PowerShell)",
    btnUnix: "Copy (Mac / Linux Terminal)",
    notePc: "1 command · Auto-detects GPU (NVIDIA / AMD / Apple Silicon) + low-priority CPU · 0 account · Ctrl+C to stop.",
    detectedWin: "Detected: Windows",
    switchToUnix: "Switch to Mac / Linux",
    detectedUnix: "Detected: Mac / Linux",
    switchToWin: "Switch to Windows",
    copied: "Copied ✓",
    updatedPrefix: "Updated: ",
    deskOffline: "Desk offline",
    deskUnavail: "Live status unavailable",
    zeroActivePill: "0 active node — be the first to join!",
    zeroActiveSub: "No contributor connected in the last 20 minutes",
    zeroActiveRow: "No active PC or agent right now. Run a command above to appear here within seconds.",
    dockedKpi: "3D Dockings Run",
    pearlsKpi: "Verified 3D Hits",
    gpuKpi: "GPU Validated (37 °C MD)",
    audKpi: "AI Audit Dossiers",
    targetsKpi: "Validated Targets (AUROC ≥ 0.70)",
    liveDeskSub: "live via Desk",
    ciQueueSub: "in CI queue",
    pendingSyncSub: "pending sync",
    httpDeskSub: "via Desk HTTP",
    dockedTabUnit: "docked",
    emptyFilter: "No molecule matches this filter.",
    showingFmt: (a, b, tot) => `Showing ${a}–${b} of ${tot} candidate${tot > 1 ? 's' : ''}`,
    prevBtn: "← Prev",
    nextBtn: "Next →",
    allBtn: "All",
    benchOk: "Benchmark PASSED",
    benchWarn: "Benchmark BLOCKED (< 0.70)",
    inProg: "pending",
    cutoffBadge: "3D Hit Cutoff (Q25 actives):",
    chemblActives: "ChEMBL actives:",
    noPoseTarget: "No 3D pose available for this target yet.",
    btn3d: "👁️ 3D View",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 Read AI Audit Dossier",
    btnSharePose: "🔗 Share 3D Pose",
    onlineLabel: "Online",
    lbLoading: "Loading leaderboard…",
    lbEmpty: "Waiting for first contributors",
    lbEmptyRow: "No contributor recorded yet.",
    finStepsDone: "✅ CPU · ✅ GPU · ✅ AI · ⏳ Lab",
    finCards: {
      "15pgdh_AI_PERI_08": { role: "AI De Novo", cls: "ai", desc: "Alkyne-free non-BBB rational design (-COO⁻ at pH 7.4). Novel InChIKey (0 hits in PubChem/ChEMBL). Passed explicit-water TIP3P MD (2.24 Å)." },
      "15pgdh_BROAD_01797": { role: "Approved Drug", cls: "drug", desc: "Filgotinib (JAK1 drug, Phase 4). #1 repurposing candidate: soluble (LogS -3.77), non-BBB, low hERG, 0.87 Å on 9PFM." },
      "15pgdh_BROAD_02565": { role: "Phase 3 Drug", cls: "drug", desc: "Losmapimod (clinical p38 MAPK). Clean clinical safety profile, low hERG risk, strong pocket energy (ΔE -44.4 kcal/mol)." },
      "15pgdh_AI_PERI_07": { role: "AI De Novo", cls: "ai", desc: "Neutral N-acylated amide (-CONH₂, QED 0.74, 5 polar contacts). Independently audited as PROMISING_NOVEL by Claude Opus." }
    }
  },
  fr: {
    siteTitle: "OpenAgingLab — Résoudre le vieillissement ensemble",
    siteSub: "Découverte ouverte de molécules anti-vieillissement · CPU (criblage 3D) · GPU (dynamique moléculaire 37 °C) · Agents IA (audit & design)",
    livePillTitle: "Voir les contributeurs actifs en direct",
    lbBtn: "🏆 Classement",
    liveHead: "Contributeurs actifs (20 dernières minutes)",
    colContrib: "Contributeur",
    colMode: "Mode",
    colMachine: "Machine / Modèle",
    colWork: "Cible & Shard",
    colSession: "Dockings session",
    colLastSeen: "Dernier signal",
    colCores: "Machine / Cœurs",
    colContribs: "Contributions (CPU · GPU · IA)",
    colPoints: "Points",
    disclaimerLead: "<strong>⚠️ Hypothèses <em>in silico</em> uniquement</strong> — Les scores 3D sont des prédictions physiques, pas une preuve d'efficacité. Pipeline ouvert en 4 étapes :",
    step1: "1. 💻 CPU · Candidat 3D",
    step2: "2. 🎮 GPU · Stabilité 37 °C (MD)",
    step3: "3. 🤖 Agent IA · Audit & Design",
    step4: "4. 🧪 Wet-Lab · IC50 expérimental",
    joinHead: "⚡ Rejoindre la recherche en 10 secondes — 100 % anonyme par défaut :",
    tabAgent: "🤖 Via mon IA (Recommandé)",
    tabPc: "⚡ Commande directe (Terminal)",
    guideLink: "Guide (join.txt)",
    handlePlaceholder: "🏆 Pseudo ou @GitHub pour les points (optionnel)",
    finTitle: "🏆 Top Finalistes — Prêts pour la validation Labo (15-PGDH)",
    finColab: "🧪 Boltz-2 Colab (Niveau 3B)",
    finReport: "📊 Rapport Niveau 3A",
    finSub: "Validés en docking multi-conformations Vina, Dynamique Moléculaire GPU 310 K, audit IA ChEMBL/PubMed et contrôle pré-labo pH 7,4 / hERG / cerveau.",
    fAll: "Tous",
    fGpu: "🎮 Validés GPU",
    fAudited: "Audités IA",
    fAi: "🤖 Design IA",
    fDrugs: "Médicaments",
    fCatalog: "Catalogue",
    searchPlaceholder: "Rechercher molécule ou source…",
    colMol: "Molécule",
    colPhase: "Phase",
    colScore: "Score",
    colTanim: "Tanim.",
    colStatus: "Statut",
    viewerTitle: "Visualiseur 3D de la poche catalytique",
    posePlaceholder: "Clique sur une molécule avec vue 3D pour l'inspecter dans la poche.",
    wetlabTitle: "🧪 Financer les vrais tests Wet-Lab (Sponsors & Mécénat Open-Science)",
    wetlabCta: "+ Sponsoriser un test labo →",
    wetlabSub: "100 % des données, poses 3D et résultats expérimentaux (positifs comme négatifs) sont publiés en open-source. Zéro vente de compléments : les sponsors financent directement les essais indépendants en CRO.",
    wl1Price: "~200 € · Sponsor Longévité",
    wl1Title: "1 test automatisé sur <em>C. elegans</em>",
    wl1Desc: "Mesure de survie réelle sur organisme entier pour 1 molécule prioritaire + logo sur l'observatoire.",
    wl2Price: "~1 200 € · Sponsor Enzymologie CRO",
    wl2Title: "1 courbe dose-réponse <em>IC50</em> humaine (8 points)",
    wl2Desc: "Validation biochimique en laboratoire indépendant (ex. 15-PGDH recombinante sur <code>AI_PERI_08</code>, <code>filgotinib</code> ou <code>losmapimod</code>) + facture et données brutes publiées.",
    lbTitle: "🏆 Classement des contributeurs (Live + Vérifiés)",
    btnAgent: "Copier pour mon IA",
    noteAgent: "Colle dans Claude Code, Antigravity, Codex, Cursor, ChatGPT ou Gemini : ton IA gère tout (audits IA 0 install, ou prêt CPU/GPU sécurisé en te demandant avant).",
    btnWin: "Copier (PowerShell Windows)",
    btnUnix: "Copier (Terminal Mac / Linux)",
    notePc: "1 seule commande · Détecte automatiquement GPU (NVIDIA / AMD / Mac Apple Silicon) + CPU en basse priorité · 0 compte · Ctrl+C pour arrêter.",
    detectedWin: "Détecté : Windows",
    switchToUnix: "Passer sur Mac / Linux",
    detectedUnix: "Détecté : Mac / Linux",
    switchToWin: "Passer sur Windows",
    copied: "Copié ✓",
    updatedPrefix: "Mis à jour : ",
    deskOffline: "Desk hors-ligne",
    deskUnavail: "Statut live indisponible",
    zeroActivePill: "0 nœud actif — sois le premier à rejoindre !",
    zeroActiveSub: "Aucun contributeur connecté ces 20 dernières minutes",
    zeroActiveRow: "Aucun PC ou agent actif pour le moment. Lance une commande ci-dessus pour apparaître ici en quelques secondes.",
    dockedKpi: "Dockings 3D réalisés",
    pearlsKpi: "Candidats 3D vérifiés",
    gpuKpi: "Validés GPU (MD 37 °C)",
    audKpi: "Dossiers audités IA",
    targetsKpi: "Cibles validées (AUROC ≥ 0,70)",
    liveDeskSub: "live via Desk",
    ciQueueSub: "en file CI",
    pendingSyncSub: "en attente sync",
    httpDeskSub: "via Desk HTTP",
    dockedTabUnit: "dockés",
    emptyFilter: "Aucune molécule ne correspond à ce filtre.",
    showingFmt: (a, b, tot) => `Affichage ${a}–${b} sur ${tot} candidat${tot > 1 ? 's' : ''}`,
    prevBtn: "← Préc.",
    nextBtn: "Suiv. →",
    allBtn: "Tous",
    benchOk: "Benchmark VALIDÉ",
    benchWarn: "Benchmark BLOQUÉ (< 0,70)",
    inProg: "en cours",
    cutoffBadge: "Seuil Candidat 3D (Q25 actifs) :",
    chemblActives: "Actifs ChEMBL :",
    noPoseTarget: "Aucune pose 3D disponible pour cette cible pour le moment.",
    btn3d: "👁️ Vue 3D",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 Lire le dossier d'audit IA",
    btnSharePose: "🔗 Partager cette pose 3D",
    onlineLabel: "En ligne",
    lbLoading: "Chargement du classement…",
    lbEmpty: "En attente des premiers contributeurs",
    lbEmptyRow: "Aucun contributeur enregistré pour l'instant.",
    finStepsDone: "✅ CPU · ✅ GPU · ✅ IA · ⏳ Labo",
    finCards: {
      "15pgdh_AI_PERI_08": { role: "AI De Novo", cls: "ai", desc: "Design rationnel sans alcyne ni passage cerveau (-COO⁻ pH 7,4). InChIKey inédit (absent de PubChem/ChEMBL). Validé en eau explicite TIP3P (2,24 Å)." },
      "15pgdh_BROAD_01797": { role: "Approuvé", cls: "drug", desc: "Filgotinib (approuvé JAK1, Phase 4). N°1 du repositionnement : soluble (LogS -3,77), non-BHE, hERG faible, 0,87 Å sur 9PFM." },
      "15pgdh_BROAD_02565": { role: "Phase 3", cls: "drug", desc: "Losmapimod (p38 MAPK clinique). Profil sécurité clinique solide, risque hERG faible, forte énergie d'interaction (ΔE -44,4 kcal/mol)." },
      "15pgdh_AI_PERI_07": { role: "AI De Novo", cls: "ai", desc: "Amide N-acylé neutre (-CONH₂, QED 0,74, 5 contacts polaires). Approuvé indépendamment PROMISING_NOVEL par Claude Opus." }
    }
  }
};

function t(key) {
  const dict = I18N[activeLang] || I18N.en;
  return dict[key] !== undefined ? dict[key] : (I18N.en[key] ?? key);
}

function applyStaticI18n() {
  document.documentElement.lang = activeLang;
  document.querySelectorAll(".lang-btn[data-lang]").forEach(el => {
    el.classList.toggle("active", el.getAttribute("data-lang") === activeLang);
  });
  document.querySelectorAll("[data-i18n]").forEach(el => {
    el.textContent = t(el.getAttribute("data-i18n"));
  });
  document.querySelectorAll("[data-i18n-html]").forEach(el => {
    el.innerHTML = t(el.getAttribute("data-i18n-html"));
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
    el.placeholder = t(el.getAttribute("data-i18n-placeholder"));
  });
  document.querySelectorAll("[data-i18n-title]").forEach(el => {
    el.title = t(el.getAttribute("data-i18n-title"));
  });
}

function setLang(lang) {
  activeLang = (lang === "fr") ? "fr" : "en";
  try { localStorage.setItem("oad_lang", activeLang); } catch (_e) {}
  applyStaticI18n();
  renderJoinBox();
  if (DATA) {
    document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
    renderSummaryStats();
    renderFinalists();
    renderTabs();
    const curTarget = DATA.targets[activeTargetIdx];
    if (curTarget) {
      updateTargetHeader(curTarget);
      renderTable();
      if (selectedPoseId && DATA.poses[selectedPoseId]) {
        showPose(curTarget.target_id, selectedPoseId, false);
      }
    }
    renderLeaderboard();
  }
  if (lastLiveStatus) renderLivePanel(lastLiveStatus);
}

function escHtml(val) {
  return String(val ?? "").replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

function sanitizeHandle(raw) {
  return String(raw || "").trim().replace(/[^A-Za-z0-9@._-]/g, "").slice(0, 32);
}

function formatContributorName(name) {
  const s = String(name || "");
  const m = /^@([A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)$/.exec(s);
  if (m) {
    return `<a class="gh-handle" href="https://github.com/${encodeURIComponent(m[1])}" target="_blank" rel="noopener noreferrer">${escHtml(s)}</a>`;
  }
  return `<strong>${escHtml(s)}</strong>`;
}

function getSiteBase() {
  if (window.location.protocol === "http:" || window.location.protocol === "https:") {
    const cleanPath = window.location.pathname.replace(/\/index\.html$/, "").replace(/\/+$/, "");
    return window.location.origin + cleanPath;
  }
  return "https://openaginglab.org";
}

function toggleJoinOs() {
  detectedOs = (detectedOs === "win") ? "unix" : "win";
  renderJoinBox();
}

function renderJoinBox() {
  const base = getSiteBase();
  const handle = sanitizeHandle(document.getElementById("joinHandle")?.value || "");
  const osWrap = document.getElementById("osSwitchWrap");
  let cmd = "";
  let btn = "";
  let note = "";

  if (activeJoinMode === "pc") {
    if (detectedOs === "win") {
      cmd = handle ? `$env:OAD_NODE="${handle}"; irm ${base}/join.ps1 | iex` : `irm ${base}/join.ps1 | iex`;
      btn = t("btnWin");
      if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedWin"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToUnix"))}</button>`;
    } else {
      cmd = handle ? `curl -sSL ${base}/join.sh | OAD_NODE="${handle}" bash` : `curl -sSL ${base}/join.sh | bash`;
      btn = t("btnUnix");
      if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedUnix"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToWin"))}</button>`;
    }
    note = t("notePc");
  } else {
    cmd = handle ? `Read ${base}/join.txt and follow it. Handle: ${handle}` : `Read ${base}/join.txt and follow it.`;
    btn = t("btnAgent");
    note = t("noteAgent");
    if (osWrap) osWrap.innerHTML = "";
  }

  document.getElementById("joinCmd").textContent = cmd;
  document.getElementById("copyBtn").textContent = btn;
  document.getElementById("joinNote").textContent = note;
  document.querySelectorAll(".join-tab[data-join]").forEach(el => {
    el.classList.toggle("active", el.getAttribute("data-join") === activeJoinMode);
  });
}

function setJoinMode(mode) {
  activeJoinMode = (mode === "pc") ? "pc" : "agent";
  renderJoinBox();
}

function toggleLivePanel() {
  document.getElementById("liveNodesPanel").classList.toggle("open");
}

function scrollToLeaderboard() {
  const el = document.getElementById("leaderboardSection");
  if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
}

function formatAgo(isoStr) {
  if (!isoStr) return "-";
  const sec = Math.max(0, Math.round((Date.now() - Date.parse(isoStr)) / 1000));
  if (activeLang === "fr") {
    if (sec < 60) return `il y a ${sec}s`;
    if (sec < 3600) return `il y a ${Math.round(sec / 60)} min`;
    return `il y a ${Math.round(sec / 3600)} h`;
  }
  if (sec < 60) return `${sec}s ago`;
  if (sec < 3600) return `${Math.round(sec / 60)}m ago`;
  return `${Math.round(sec / 3600)}h ago`;
}

function deskHeaders() {
  const headers = { "apikey": OAD_DESK_KEY, "Content-Type": "application/json" };
  if (OAD_DESK_KEY.startsWith("eyJ")) headers["Authorization"] = "Bearer " + OAD_DESK_KEY;
  return headers;
}

function renderLivePanel(st) {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  const tbody = document.getElementById("liveNodesBody");
  const summaryEl = document.getElementById("livePanelSummary");
  const total = st.active_total || 0;
  const cores = st.total_cores || 0;
  const agents = st.active_agent || 0;
  const cpuNodes = st.active_cpu || 0;
  if (total === 0) {
    dot.classList.add("idle");
    pillText.textContent = t("zeroActivePill");
    summaryEl.textContent = t("zeroActiveSub");
    tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">${escHtml(t("zeroActiveRow"))}</td></tr>`;
    return;
  }
  dot.classList.remove("idle");
  const fr = (activeLang === "fr");
  const parts = [fr ? `${total} actif${total > 1 ? 's' : ''} en direct` : `${total} live active`];
  if (cores > 0) parts.push(fr ? `${cores} cœurs CPU` : `${cores} CPU cores`);
  if (agents > 0) parts.push(fr ? `${agents} agent${agents > 1 ? 's' : ''} IA` : `${agents} AI agent${agents > 1 ? 's' : ''}`);
  pillText.textContent = parts.join(" · ");
  summaryEl.textContent = fr
    ? `${cpuNodes} CPU · ${agents} Agent(s) · ${st.pending_submissions || 0} soumission(s) Desk`
    : `${cpuNodes} CPU · ${agents} Agent(s) · ${st.pending_submissions || 0} Desk queued`;
  tbody.innerHTML = (st.nodes || []).map(n => {
    const mode = ["cpu", "agent", "gpu"].includes(n.mode) ? n.mode : "cpu";
    const machine = mode === "agent"
      ? [n.agent_tool || "AI Agent", n.model].filter(Boolean).join(" · ")
      : `${n.os || "-"} ${n.arch || ""} (${n.cores || 0} ${fr ? 'cœurs' : 'cores'})`.trim();
    const work = [n.target_id, n.shard].filter(Boolean).join(" / ") || "-";
    return `<tr>
      <td>${formatContributorName(n.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(machine)}</td>
      <td><code>${escHtml(work)}</code></td>
      <td class="col-hide-md">${(n.docked_count || 0).toLocaleString()}</td>
      <td style="color:var(--muted)">${formatAgo(n.last_seen_at)}</td>
    </tr>`;
  }).join("");
}

async function refreshLiveStatus() {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  if (!OAD_DESK_URL || !OAD_DESK_KEY) {
    pillText.textContent = t("deskOffline");
    renderLeaderboard();
    return;
  }
  try {
    const [liveResp, lbResp] = await Promise.all([
      fetch(`${OAD_DESK_URL}/rest/v1/rpc/oad_live_status`, {
        method: "POST", headers: deskHeaders(), body: JSON.stringify({ p_window_minutes: 20 })
      }),
      fetch(`${OAD_DESK_URL}/rest/v1/rpc/oad_leaderboard`, {
        method: "POST", headers: deskHeaders(), body: JSON.stringify({ p_limit: 20 })
      })
    ]);
    if (!liveResp.ok) throw new Error("HTTP " + liveResp.status);
    const st = await liveResp.json();
    lastLiveStatus = st;
    if (lbResp.ok) {
      lastLeaderboard = await lbResp.json();
      renderSummaryStats();
      renderLeaderboard();
    }
    renderLivePanel(st);
  } catch (_err) {
    dot.classList.add("idle");
    pillText.textContent = t("deskUnavail");
    renderLeaderboard();
  }
}

function renderLeaderboard() {
  const tbody = document.getElementById("leaderboardBody");
  const summaryEl = document.getElementById("lbSummary");
  if (!tbody) return;
  const merged = new Map();
  if (DATA && Array.isArray(DATA.contributors)) {
    for (const c of DATA.contributors) {
      const vsubs = c.verified_submissions || 0;
      merged.set(c.node_name, {
        node_name: c.node_name,
        mode: "cpu",
        os: "",
        cores: 0,
        docked_count: 0,
        verified_subs: vsubs,
        pearls_desk: 0,
        gpu_md_count: 0,
        audits_count: 0,
        points: vsubs * 10,
        active: false,
        last_seen_at: ""
      });
    }
  }
  if (lastLeaderboard && Array.isArray(lastLeaderboard.leaderboard)) {
    for (const row of lastLeaderboard.leaderboard) {
      const prev = merged.get(row.node_name) || { verified_subs: 0, points: 0 };
      const gpuCnt = row.gpu_md_count || 0;
      const audCnt = row.audits_count || 0;
      const dockCnt = row.docked_count || 0;
      const pearlCnt = row.pearls_count || 0;
      const fallbackPts = Math.floor(dockCnt / 100) + pearlCnt * 10 + gpuCnt * 25 + audCnt * 50;
      const pts = (typeof row.points === "number" ? row.points : fallbackPts);
      merged.set(row.node_name, {
        node_name: row.node_name,
        mode: row.mode || "cpu",
        os: row.os || "",
        cores: row.cores || 0,
        docked_count: dockCnt,
        verified_subs: prev.verified_subs || 0,
        pearls_desk: pearlCnt,
        gpu_md_count: gpuCnt,
        audits_count: audCnt,
        points: Math.max(pts, prev.points || 0),
        active: !!row.active,
        last_seen_at: row.last_seen_at || ""
      });
    }
  }
  const items = Array.from(merged.values()).sort((a, b) => {
    if (a.active !== b.active) return a.active ? -1 : 1;
    if ((b.points || 0) !== (a.points || 0)) return (b.points || 0) - (a.points || 0);
    return (b.docked_count || 0) - (a.docked_count || 0);
  });
  if (items.length === 0) {
    summaryEl.textContent = t("lbEmpty");
    tbody.innerHTML = `<tr><td colspan="7" style="color:var(--muted)">${escHtml(t("lbEmptyRow"))}</td></tr>`;
    return;
  }
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const pending = lastLeaderboard ? (lastLeaderboard.pending_submissions || 0) : 0;
  const fr = (activeLang === "fr");
  summaryEl.textContent = fr
    ? `${items.length} contributeur(s) · ${deskDocked.toLocaleString()} dockings · ${deskGpu} GPU MD · ${deskAudits} audits Desk · ${pending} en attente CI`
    : `${items.length} contributor(s) · ${deskDocked.toLocaleString()} dockings · ${deskGpu} GPU MD · ${deskAudits} Desk audits · ${pending} CI pending`;
  tbody.innerHTML = items.map((c, idx) => {
    const mode = ["cpu", "agent", "gpu"].includes(c.mode) ? c.mode : "cpu";
    const statusDot = `<span class="live-dot ${c.active ? '' : 'idle'}" style="display:inline-block;margin-right:6px"></span>`;
    const mach = [c.os || "-", c.cores ? `${c.cores} ${fr ? 'cœurs' : 'cores'}` : ""].filter(Boolean).join(" · ");
    const parts = [];
    if (c.docked_count > 0) parts.push(`${c.docked_count.toLocaleString()} dock`);
    const pTotal = Math.max(c.verified_subs || 0, c.pearls_desk || 0);
    if (pTotal > 0) parts.push(`${pTotal} ${fr ? 'perles' : 'hits'}`);
    if (c.gpu_md_count > 0) parts.push(`${c.gpu_md_count} GPU MD`);
    if (c.audits_count > 0) parts.push(`${c.audits_count} ${fr ? 'audits IA' : 'AI audits'}`);
    const contribStr = parts.length ? parts.join(" · ") : "0";
    return `<tr>
      <td>${idx + 1}</td>
      <td>${statusDot}${formatContributorName(c.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(mach)}</td>
      <td>${escHtml(contribStr)}</td>
      <td><strong>${(c.points || 0).toLocaleString()} pts</strong></td>
      <td class="col-hide-md" style="color:var(--muted)">${c.active ? t("onlineLabel") : formatAgo(c.last_seen_at)}</td>
    </tr>`;
  }).join("");
}

function renderSummaryStats() {
  if (!DATA) return;
  const s = DATA.summary;
  const valLabel = (s.targets_validated !== undefined && s.targets_total !== undefined)
    ? `${s.targets_validated} / ${s.targets_total}`
    : s.targets_active;
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const pending = lastLeaderboard ? (lastLeaderboard.pending_submissions || 0) : 0;

  const dockedDisplay = Math.max(s.total_docked || 0, deskDocked);
  const dockedSub = deskDocked > 0 ? `<div class="sub-mini">${deskDocked.toLocaleString()} ${escHtml(t("liveDeskSub"))}</div>` : "";
  const pearlsSub = pending > 0 ? `<div class="sub-mini">+ ${pending.toLocaleString()} ${escHtml(t("ciQueueSub"))}</div>` : "";
  const gpuStatic = s.total_gpu_validated ?? 0;
  const gpuDisplay = Math.max(gpuStatic, deskGpu);
  const gpuSub = deskGpu > gpuStatic ? `<div class="sub-mini">+${(deskGpu - gpuStatic).toLocaleString()} ${escHtml(t("pendingSyncSub"))}</div>` : "";
  const audStatic = s.total_audited ?? 0;
  const audDisplay = Math.max(audStatic, deskAudits);
  const audSub = deskAudits > 0 ? `<div class="sub-mini">${deskAudits.toLocaleString()} ${escHtml(t("httpDeskSub"))}</div>` : "";

  document.getElementById("summaryStats").innerHTML = [
    [t("dockedKpi"), dockedDisplay.toLocaleString(), dockedSub],
    [t("pearlsKpi"), (s.total_pearls || 0).toLocaleString(), pearlsSub],
    [t("gpuKpi"), gpuDisplay.toLocaleString(), gpuSub],
    [t("audKpi"), audDisplay.toLocaleString(), audSub],
    [t("targetsKpi"), valLabel, ""]
  ].map(([k,v,sub]) => `<div class="stat"><div class="k">${escHtml(k)}</div><div class="v">${v}</div>${sub}</div>`).join("");
}

function renderFinalists() {
  const grid = document.getElementById("finalistsGrid");
  if (!grid || !DATA) return;
  const cardsMeta = (I18N[activeLang] || I18N.en).finCards;
  const order = ["15pgdh_AI_PERI_08", "15pgdh_BROAD_01797", "15pgdh_BROAD_02565", "15pgdh_AI_PERI_07"];
  const allRows = [];
  for (const trg of DATA.targets || []) {
    for (const p of trg.pearls || []) allRows.push({ target_id: trg.target_id, row: p });
  }
  const byId = new Map(allRows.map(x => [x.row.id, x]));
  const cards = [];
  for (const id of order) {
    const found = byId.get(id);
    if (!found) continue;
    const r = found.row;
    const meta = cardsMeta[id] || { role: "Finalist", cls: "", desc: r.audit_reason || "" };
    const sc = r.consensus_kcal ?? r.score_kcal;
    const mdTxt = r.md_verdict
      ? `MD ${r.md_replicates > 1 ? r.md_replicates + '×100ps' : '50ps'}: ${r.md_rmsd_mean_A} Å`
      : "MD: -";
    const deTxt = (r.md_interaction_kcal !== undefined && r.md_interaction_kcal !== null)
      ? `ΔE ${r.md_interaction_kcal}` : "";
    const hasDossier = !!(DATA.dossiers && DATA.dossiers[id]);
    cards.push(`<div class="fin-card">
      <div class="fin-top">
        <div class="fin-title">${escHtml(r.name)}</div>
        <span class="fin-role ${escHtml(meta.cls)}">${escHtml(meta.role)}</span>
      </div>
      <div class="fin-desc">${escHtml(meta.desc)}</div>
      <div class="fin-metrics">
        <span class="fin-chip ok">Vina ${sc} kcal/mol</span>
        <span class="fin-chip ok">${escHtml(mdTxt)}</span>
        ${deTxt ? `<span class="fin-chip">${escHtml(deTxt)} kcal</span>` : ""}
      </div>
      <div class="fin-steps">${escHtml(t("finStepsDone"))}</div>
      <div class="fin-actions">
        <button type="button" class="btn-mini" onclick="focusFinalist('${escHtml(found.target_id)}','${escHtml(id)}')">${escHtml(t("btn3d"))}</button>
        ${hasDossier ? `<button type="button" class="btn-mini" onclick="openDossier('${escHtml(id)}')">${escHtml(t("btnDossier"))}</button>` : ""}
      </div>
    </div>`);
  }
  grid.innerHTML = cards.join("");
}

function focusFinalist(tid, molId) {
  if (!DATA) return;
  const idx = DATA.targets.findIndex(trg => trg.target_id === tid);
  if (idx >= 0) {
    setFilter("all");
    selectTarget(idx, molId);
    document.getElementById("viewerPanel")?.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }
}

function init() {
  applyStaticI18n();
  setJoinMode("agent");
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderSummaryStats();
  renderFinalists();
  renderLeaderboard();

  const params = new URLSearchParams(window.location.search);
  const reqTarget = params.get("target");
  const reqMol = params.get("mol");
  let startIdx = 0;
  if (reqTarget) {
    const foundIdx = DATA.targets.findIndex(trg => trg.target_id === reqTarget);
    if (foundIdx >= 0) startIdx = foundIdx;
  }
  renderTabs();
  selectTarget(startIdx, reqMol || "");
}

function renderTabs() {
  const el = document.getElementById("targetTabs");
  el.innerHTML = DATA.targets.map((trg, i) => {
    const pil = trg.pillar ? `<span class="pillar-tag">[${escHtml(trg.pillar)}]</span>` : "";
    return `<button class="tab ${i===activeTargetIdx?'active':''}" onclick="selectTarget(${i})">${pil}${escHtml(trg.gene)} (${escHtml(trg.target_id)}) — ${trg.docked_count} ${escHtml(t("dockedTabUnit"))}</button>`;
  }).join("");
}

function getTierRank(row) {
  if (row.audit_verdict === "PROMISING_NOVEL") return 0;
  if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") return 4;
  if (row.audit_verdict) return 3;
  const st = String(row.status || "");
  if (st === "CANDIDAT_3D" || st === "PASS_PEARL" || st === "PEARL") return 1;
  if (st === "PASS_STRONG_HIT") return 2;
  if (st.startsWith("FAIL_")) return 5;
  return 3;
}

function getSortedRows(t) {
  const merged = [...t.pearls, ...t.top_hits.filter(h => !t.pearls.some(p => p.id === h.id))];
  return merged.sort((a, b) => {
    const ra = getTierRank(a);
    const rb = getTierRank(b);
    if (ra !== rb) return ra - rb;
    const sa = Number(a.consensus_kcal ?? a.score_kcal ?? 0);
    const sb = Number(b.consensus_kcal ?? b.score_kcal ?? 0);
    return sa - sb;
  });
}

function setFilter(f) {
  activeFilter = f;
  currentPage = 1;
  document.querySelectorAll(".f-chip").forEach(el => {
    el.classList.toggle("active", el.getAttribute("data-filter") === f);
  });
  renderTable();
}

function onSearchInput() {
  currentPage = 1;
  renderTable();
}

function setPage(p) {
  currentPage = Math.max(1, p);
  renderTable();
  const wrap = document.getElementById("hitsTableWrap");
  if (wrap) wrap.scrollTop = 0;
}

function setPageSize(sz) {
  pageSize = sz;
  currentPage = 1;
  renderTable();
  const wrap = document.getElementById("hitsTableWrap");
  if (wrap) wrap.scrollTop = 0;
}

function rowMatchesFilter(row) {
  const src = String(row.source || "").toLowerCase();
  if (activeFilter === "gpu" && !row.md_verdict) return false;
  if (activeFilter === "ai" && !src.includes("ai-design")) return false;
  if (activeFilter === "broadhub" && !src.includes("broadhub")) return false;
  if (activeFilter === "chembl" && !src.includes("chembl")) return false;
  if (activeFilter === "audited" && !row.audit_verdict) return false;
  const q = (document.getElementById("molSearch")?.value || "").trim().toLowerCase();
  if (q) {
    const hay = `${row.name || ""} ${row.source || ""} ${row.phase || ""} ${row.id || ""}`.toLowerCase();
    if (!hay.includes(q)) return false;
  }
  return true;
}

function updateFilterCounts(allRows) {
  const counts = {
    all: allRows.length,
    gpu: allRows.filter(r => !!r.md_verdict).length,
    audited: allRows.filter(r => !!r.audit_verdict).length,
    ai: allRows.filter(r => String(r.source || "").toLowerCase().includes("ai-design")).length,
    broadhub: allRows.filter(r => String(r.source || "").toLowerCase().includes("broadhub")).length,
    chembl: allRows.filter(r => String(r.source || "").toLowerCase().includes("chembl")).length
  };
  for (const [k, v] of Object.entries(counts)) {
    const el = document.getElementById("fc-" + k);
    if (el) el.textContent = `(${v})`;
  }
}

function getStatusPill(row) {
  const fr = (activeLang === "fr");
  let pill = `<span class="pill s1">STAGE 1</span>`;
  if (row.audit_verdict === "PROMISING_NOVEL") {
    pill = `<span class="pill audit-ok">${fr ? 'AUDITÉ IA · PROMETTEUR' : 'AI AUDITED · PROMISING'}</span>`;
  } else if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") {
    pill = `<span class="pill audit-rej">${fr ? 'AUDITÉ IA · ÉCARTÉ' : 'AI AUDITED · REJECTED'}</span>`;
  } else if (row.audit_verdict) {
    pill = `<span class="pill audit-other">${fr ? 'AUDITÉ IA' : 'AI AUDITED'}</span>`;
  } else {
    const st = String(row.status || "");
    if (st === "CANDIDAT_3D" || st === "PASS_PEARL" || st === "PEARL") {
      pill = `<span class="pill cand3d">${fr ? 'CANDIDAT 3D' : '3D HIT'}</span>`;
    } else if (st === "PASS_STRONG_HIT") {
      pill = `<span class="pill hit">${fr ? 'HIT FORT 3D' : 'STRONG HIT'}</span>`;
    } else if (st.startsWith("FAIL_")) {
      pill = `<span class="pill fail">${fr ? 'ÉCHEC STAGE 2' : 'FAIL STAGE 2'}</span>`;
    }
  }
  const hasDossier = !!(DATA.dossiers && DATA.dossiers[row.id]);
  if (hasDossier) {
    pill += `<button type="button" class="btn-mini" onclick="event.stopPropagation(); openDossier('${escHtml(row.id)}')">${escHtml(t("btnDossier"))}</button>`;
  }
  if (row.md_verdict) {
    const reps = Number(row.md_replicates || 1);
    const stdTxt = (reps > 1 && row.md_rmsd_std_A !== undefined && row.md_rmsd_std_A !== null) ? `±${row.md_rmsd_std_A}` : "";
    const rmsdTxt = row.md_rmsd_mean_A !== undefined && row.md_rmsd_mean_A !== null ? ` · ${row.md_rmsd_mean_A}${stdTxt} Å` : "";
    const deepTxt = reps > 1 ? ` ${reps}×${Math.round(row.md_ps || 100)}ps` : "";
    if (row.md_verdict === "STABLE_BINDER") {
      pill += `<span class="pill md-ok">🎮 MD${deepTxt} STABLE${rmsdTxt}</span>`;
    } else if (row.md_verdict === "MARGINAL_BINDER") {
      pill += `<span class="pill md-warn">🎮 MD${deepTxt} MARGINAL${rmsdTxt}</span>`;
    } else {
      pill += `<span class="pill md-bad">🎮 MD${deepTxt} ${fr ? 'INSTABLE' : 'UNSTABLE'}${rmsdTxt}</span>`;
    }
  }
  return pill;
}

function renderTable() {
  const trg = DATA.targets[activeTargetIdx];
  if (!trg) return;
  const allRows = getSortedRows(trg);
  updateFilterCounts(allRows);
  const rows = allRows.filter(rowMatchesFilter);
  const tbody = document.getElementById("hitsBody");
  const summaryEl = document.getElementById("tableSummary");
  const pagerEl = document.getElementById("tablePager");
  if (rows.length === 0) {
    tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">${escHtml(t("emptyFilter"))}</td></tr>`;
    if (summaryEl) summaryEl.textContent = "0";
    if (pagerEl) pagerEl.innerHTML = "";
    return;
  }
  const effectiveSize = pageSize === 0 ? rows.length : pageSize;
  const totalPages = Math.max(1, Math.ceil(rows.length / effectiveSize));
  if (currentPage > totalPages) currentPage = totalPages;
  const startIdx = (currentPage - 1) * effectiveSize;
  const pageRows = rows.slice(startIdx, startIdx + effectiveSize);
  tbody.innerHTML = pageRows.map(row => {
    const sc = row.consensus_kcal ?? row.score_kcal;
    const has3d = !!DATA.poses[row.id];
    const sel = row.id === selectedPoseId ? "selected" : "";
    return `<tr class="${has3d ? 'clickable' : ''} ${sel}" data-row-id="${escHtml(row.id)}" onclick="showPose('${escHtml(trg.target_id)}','${escHtml(row.id)}',true)">
      <td><span class="mol-name">${escHtml(row.name)}</span><span class="mol-sub" title="${escHtml(row.source)}">${escHtml(row.source)}</span></td>
      <td class="col-hide-md">${escHtml(row.phase || '-')}</td>
      <td class="num-col"><strong>${sc}</strong></td>
      <td class="num-col col-hide-md">${row.max_tanimoto ?? '-'}</td>
      <td class="num-col col-hide-md">${row.qed ?? '-'}</td>
      <td><div class="status-cell">${getStatusPill(row)}</div></td>
    </tr>`;
  }).join("");
  if (summaryEl) {
    summaryEl.textContent = (I18N[activeLang] || I18N.en).showingFmt(startIdx + 1, startIdx + pageRows.length, rows.length);
  }
  if (pagerEl) {
    pagerEl.innerHTML = `
      <button type="button" class="pager-btn" onclick="setPage(${currentPage - 1})" ${currentPage <= 1 ? 'disabled' : ''}>${escHtml(t("prevBtn"))}</button>
      <span>Page ${currentPage} / ${totalPages}</span>
      <button type="button" class="pager-btn" onclick="setPage(${currentPage + 1})" ${currentPage >= totalPages ? 'disabled' : ''}>${escHtml(t("nextBtn"))}</button>
      <span class="pager-sep"></span>
      <button type="button" class="pager-btn ${pageSize === 15 ? 'active' : ''}" onclick="setPageSize(15)">15</button>
      <button type="button" class="pager-btn ${pageSize === 30 ? 'active' : ''}" onclick="setPageSize(30)">30</button>
      <button type="button" class="pager-btn ${pageSize === 0 ? 'active' : ''}" onclick="setPageSize(0)">${escHtml(t("allBtn"))}</button>
    `;
  }
}

function updateTargetHeader(trg) {
  document.getElementById("targetTitle").textContent = `${trg.name} [${trg.uniprot}]`;
  document.getElementById("targetRationale").textContent = trg.aging_rationale;
  const benchBadge = trg.benchmark_passed
    ? `<span class="badge ok">${escHtml(t("benchOk"))} · AUROC : ${trg.auroc ?? '-'}</span>`
    : `<span class="badge warn">${escHtml(t("benchWarn"))} · AUROC : ${trg.auroc ?? t("inProg")}</span>`;
  document.getElementById("targetBadges").innerHTML = `
    ${benchBadge}
    <span class="badge ${trg.benchmark_passed ? 'ok' : 'warn'}">EF10% : ${trg.ef10 ?? '-'}x</span>
    <span class="badge">${escHtml(t("cutoffBadge"))} ${trg.pearl_cutoff} kcal/mol</span>
    <span class="badge">${escHtml(t("chemblActives"))} ${trg.n_known_actives}</span>
  `;
}

function selectTarget(idx, requestedMol = "") {
  activeTargetIdx = idx;
  currentPage = 1;
  renderTabs();
  const trg = DATA.targets[idx];
  updateTargetHeader(trg);

  const allRows = getSortedRows(trg);
  let targetPose = null;
  if (requestedMol && DATA.poses[requestedMol]) {
    targetPose = allRows.find(r => r.id === requestedMol) || null;
  }
  if (!targetPose) {
    targetPose = allRows.find(r => !!DATA.poses[r.id]) || null;
  }
  selectedPoseId = targetPose ? targetPose.id : "";
  if (requestedMol && pageSize > 0) {
    const pos = allRows.filter(rowMatchesFilter).findIndex(r => r.id === requestedMol);
    if (pos >= 0) currentPage = Math.floor(pos / pageSize) + 1;
  }
  renderTable();

  if (targetPose) {
    showPose(trg.target_id, targetPose.id);
  } else {
    renderReceptorOnly(trg);
  }
}

function ensureViewer() {
  const el = document.getElementById("viewer3d");
  if (!viewer) {
    viewer = $3Dmol.createViewer(el, { backgroundColor: "#060913" });
    el.addEventListener("wheel", (e) => {
      e.preventDefault();
      e.stopImmediatePropagation();
      if (!viewer) return;
      const dy = e.deltaY !== 0 ? e.deltaY : -(e.wheelDelta || 0);
      if (!dy) return;
      const step = Math.min(2.5, Math.max(0.35, Math.abs(dy) / 100));
      const factor = dy < 0 ? Math.pow(1.12, step) : Math.pow(1 / 1.12, step);
      viewer.zoom(factor);
      viewer.render();
    }, { passive: false, capture: true });
  }
  return viewer;
}

function renderReceptorOnly(t) {
  ensureViewer();
  viewer.clear();
  const rec = DATA.receptors[t.target_id];
  if (rec) {
    viewer.addModel(rec, "pdb");
    viewer.setStyle({}, { cartoon: { color: "spectrum", opacity: 0.85 } });
    viewer.zoomTo({ within: { distance: 12, sel: { x: t.box.center_x, y: t.box.center_y, z: t.box.center_z } } });
    viewer.render();
  }
  document.getElementById("poseMeta").textContent = t("noPoseTarget");
}

const AD_ELEM = {
  A: "C", C: "C",
  N: "N", NA: "N", NS: "N",
  O: "O", OA: "O", OS: "O",
  S: "S", SA: "S",
  H: "H", HD: "H", HS: "H",
  P: "P", F: "F",
  CL: "CL", Cl: "CL",
  BR: "BR", Br: "BR",
  I: "I", FE: "FE", ZN: "ZN", MG: "MG", CA: "CA", MN: "MN"
};

function pdbqtToCleanPdb(txt) {
  const lines = String(txt || "").split(/\r?\n/);
  const out = [];
  let sx = 0, sy = 0, sz = 0, count = 0;
  for (const raw of lines) {
    const head = raw.slice(0, 6);
    if (head === "ENDMDL") break;
    if (head !== "ATOM  " && head !== "HETATM") continue;
    const x = parseFloat(raw.slice(30, 38));
    const y = parseFloat(raw.slice(38, 46));
    const z = parseFloat(raw.slice(46, 54));
    if (Number.isFinite(x) && Number.isFinite(y) && Number.isFinite(z)) {
      sx += x; sy += y; sz += z; count += 1;
    }
    const rawType = raw.slice(76, 79).trim().toUpperCase();
    const fallback = raw.slice(12, 16).replace(/[^A-Za-z]/g, "").slice(0, 2).toUpperCase();
    const elem = AD_ELEM[rawType] || AD_ELEM[fallback] || (rawType ? rawType.slice(0, 2) : "C");
    const fixed = ("HETATM" + raw.slice(6, 66)).padEnd(76, " ") + elem.padStart(2, " ");
    out.push(fixed);
  }
  out.push("END");
  return {
    pdb: out.join("\n"),
    count,
    center: count > 0 ? { x: sx / count, y: sy / count, z: sz / count } : null
  };
}

function showPose(tid, poseId, fromUser = false) {
  const t = DATA.targets[activeTargetIdx];
  const allRows = getSortedRows(t);
  const row = allRows.find(r => r.id === poseId);
  const pose = DATA.poses[poseId];
  if (!row || !pose) return;

  const parsed = pdbqtToCleanPdb(pose);
  if (parsed.count === 0) return;

  let rec = DATA.receptors[tid];
  let confLabel = "";
  const confs = Array.isArray(t.conformations) ? t.conformations : [];
  if (parsed.center && confs.length > 0) {
    let bestDist = Infinity;
    let bestCid = "";
    for (const c of confs) {
      const b = c.box;
      if (!b) continue;
      const dx = parsed.center.x - b.center_x;
      const dy = parsed.center.y - b.center_y;
      const dz = parsed.center.z - b.center_z;
      const d2 = dx * dx + dy * dy + dz * dz;
      if (d2 < bestDist) {
        bestDist = d2;
        bestCid = c.pdb_id || "";
      }
    }
    if (bestCid) {
      confLabel = bestCid;
      if (DATA.receptors[`${tid}_${bestCid}`]) rec = DATA.receptors[`${tid}_${bestCid}`];
    }
  }
  if (!rec) return;

  selectedPoseId = poseId;
  document.querySelectorAll("#hitsBody tr").forEach(tr => {
    tr.classList.toggle("selected", tr.getAttribute("data-row-id") === poseId);
  });

  ensureViewer();
  viewer.clear();
  const mRec = viewer.addModel(rec, "pdb");
  viewer.setStyle({ model: mRec }, { cartoon: { color: "#475569", opacity: 0.72 } });
  const mLig = viewer.addModel(parsed.pdb, "pdb");
  viewer.setStyle({ model: mRec, within: { distance: 4.5, sel: { model: mLig } } }, { cartoon: { color: "#475569", opacity: 0.72 }, stick: { colorscheme: "Jmol", radius: 0.12 } });
  viewer.setStyle({ model: mRec, resn: ["NAD", "ADP", "ZN"] }, { stick: { colorscheme: "yellowCarbon", radius: 0.16 } });
  viewer.setStyle({ model: mLig }, { stick: { colorscheme: "greenCarbon", radius: 0.24 }, sphere: { colorscheme: "greenCarbon", scale: 0.28 } });
  viewer.zoomTo({ model: mLig }, 450);
  viewer.zoom(0.85, 450);
  viewer.render();

  const fr = (activeLang === "fr");
  const confSpan = confLabel ? ` | Conformation : <code>${escHtml(confLabel)}</code>` : "";
  const auditLine = row.audit_verdict
    ? `<br>${fr ? 'Audit IA' : 'AI Audit'} : <code>${escHtml(row.audit_verdict)}</code> — ${escHtml(row.audit_reason || '')}`
    : '';
  const reps = Number(row.md_replicates || 1);
  const mdRunTxt = reps > 1 ? `${reps}×${row.md_ps || 100} ps` : `${row.md_ps || 50} ps`;
  const mdStdTxt = (reps > 1 && row.md_rmsd_std_A !== undefined && row.md_rmsd_std_A !== null) ? ` ± ${row.md_rmsd_std_A}` : "";
  const mdDeTxt = (row.md_interaction_kcal !== undefined && row.md_interaction_kcal !== null) ? ` · ΔE OBC2 <code>${row.md_interaction_kcal} kcal/mol</code>` : "";
  const mdConfTxt = row.md_conformation ? ` · ${escHtml(row.md_conformation)}` : "";
  const mdLine = row.md_verdict
    ? `<br>${fr ? 'Validation GPU MD' : 'GPU MD Validation'} (310 K, ${mdRunTxt}${mdConfTxt}, ${escHtml(row.md_platform || 'GPU')}) : <code>${escHtml(row.md_verdict)}</code> · ${fr ? 'RMSD moyen' : 'Mean RMSD'} <code>${row.md_rmsd_mean_A}${mdStdTxt} Å</code> · ${fr ? 'persistance contacts' : 'contact persistence'} <code>${row.md_persistence_pct}%</code>${mdDeTxt}`
    : '';
  const dossierBtn = (DATA.dossiers && DATA.dossiers[poseId])
    ? `<button type="button" class="btn-mini" onclick="openDossier('${escHtml(poseId)}')">${escHtml(t("btnReadDossier"))}</button>`
    : '';
  document.getElementById("poseMeta").innerHTML = `
    <strong>${escHtml(row.name)}</strong> (${escHtml(row.phase || '-')}) — Score : <code>${row.consensus_kcal ?? row.score_kcal} kcal/mol</code> |
    Tanimoto max ChEMBL : <code>${row.max_tanimoto ?? '-'}</code> |
    Contacts : <code>${row.contacts || '-'}</code> (${fr ? 'polaires' : 'polar'} : <code>${row.polar || '-'}</code>)${confSpan}<br>
    ${fr ? 'Résidus' : 'Residues'} : <code>${escHtml(row.residues || '-')}</code>
    ${auditLine}${mdLine}<br>
    SMILES : <code>${escHtml(row.smiles)}</code>
    <div class="pose-actions">
      <button type="button" class="btn-mini" id="sharePoseBtn" onclick="sharePoseLink('${escHtml(tid)}','${escHtml(poseId)}')">${escHtml(t("btnSharePose"))}</button>
      ${dossierBtn}
    </div>
  `;
  if (fromUser && window.innerWidth <= 1000) {
    document.getElementById("viewerPanel")?.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }
}

function sharePoseLink(tid, poseId) {
  const url = `${getSiteBase()}/?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`;
  try {
    if (window.location.protocol === "http:" || window.location.protocol === "https:") {
      window.history.replaceState(null, "", `?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`);
    }
  } catch (_e) {}
  const btn = document.getElementById("sharePoseBtn");
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(url).then(() => {
      if (btn) {
        btn.textContent = t("copied");
        setTimeout(() => { btn.textContent = t("btnSharePose"); }, 1800);
      }
    });
  }
}

function formatInlineMd(raw) {
  let s = escHtml(raw);
  s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
  s = s.replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, '$1<a href="$2" target="_blank" rel="noopener noreferrer">$2</a>');
  return s;
}

function renderMarkdown(md) {
  const lines = String(md || "").replace(/\r\n/g, "\n").split("\n");
  let out = [];
  let inList = false;
  let inTable = false;
  const closeBlocks = () => {
    if (inList) { out.push("</ul>"); inList = false; }
    if (inTable) { out.push("</tbody></table></div>"); inTable = false; }
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const trim = line.trim();
    if (!trim) { closeBlocks(); continue; }
    if (/^---+$/.test(trim)) { closeBlocks(); out.push("<hr>"); continue; }
    if (trim.startsWith("### ")) { closeBlocks(); out.push(`<h3>${formatInlineMd(trim.slice(4))}</h3>`); continue; }
    if (trim.startsWith("## ")) { closeBlocks(); out.push(`<h2>${formatInlineMd(trim.slice(3))}</h2>`); continue; }
    if (trim.startsWith("# ")) { closeBlocks(); out.push(`<h1>${formatInlineMd(trim.slice(2))}</h1>`); continue; }
    if (trim.startsWith("|") && trim.endsWith("|")) {
      const cells = trim.slice(1, -1).split("|").map(c => c.trim());
      if (cells.every(c => /^:?-{2,}:?$/.test(c))) continue;
      if (!inTable) {
        closeBlocks();
        const nextLine = (lines[i + 1] || "").trim();
        const isHeader = nextLine.startsWith("|") && /-{2,}/.test(nextLine);
        out.push('<div class="h-scroll"><table>');
        if (isHeader) {
          out.push("<thead><tr>" + cells.map(c => `<th>${formatInlineMd(c)}</th>`).join("") + "</tr></thead><tbody>");
        } else {
          out.push("<tbody><tr>" + cells.map(c => `<td>${formatInlineMd(c)}</td>`).join("") + "</tr>");
        }
        inTable = true;
      } else {
        out.push("<tr>" + cells.map(c => `<td>${formatInlineMd(c)}</td>`).join("") + "</tr>");
      }
      continue;
    }
    if (/^[-*]\s+/.test(trim)) {
      if (inTable) { out.push("</tbody></table></div>"); inTable = false; }
      if (!inList) { out.push("<ul>"); inList = true; }
      out.push(`<li>${formatInlineMd(trim.replace(/^[-*]\s+/, ""))}</li>`);
      continue;
    }
    closeBlocks();
    out.push(`<p>${formatInlineMd(trim)}</p>`);
  }
  closeBlocks();
  return out.join("\n");
}

function openDossier(molId) {
  const md = DATA && DATA.dossiers ? DATA.dossiers[molId] : "";
  if (!md) return;
  document.getElementById("dossierTitle").textContent = `Dossier d'audit IA — ${molId}`;
  document.getElementById("dossierBody").innerHTML = renderMarkdown(md);
  document.getElementById("dossierModal").classList.add("open");
}

function closeDossier() {
  document.getElementById("dossierModal").classList.remove("open");
}

function copyJoinCmd() {
  const txt = document.getElementById("joinCmd").textContent;
  const btn = document.getElementById("copyBtn");
  const prev = btn.textContent;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(() => {
      btn.textContent = t("copied");
      setTimeout(() => { btn.textContent = prev; }, 1800);
    });
  }
}

let _resizeTimer = null;
window.addEventListener("resize", () => {
  if (!viewer) return;
  clearTimeout(_resizeTimer);
  _resizeTimer = setTimeout(() => { viewer.resize(); viewer.render(); }, 150);
});
window.addEventListener("keydown", e => { if (e.key === "Escape") closeDossier(); });
window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Build OpenAgingLab static 3D observatory.")
    parser.add_argument("--html-only", action="store_true", help="Regenerate only docs/index.html without touching data.json/site_data.js.")
    args = parser.parse_args()
    if args.html_only:
        write_index_html()
    else:
        build_site()
    print(f"[site] Built {DOCS_DIR / 'index.html'}")


if __name__ == "__main__":
    main()

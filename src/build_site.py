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
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OpenAgingDock — Résoudre le vieillissement ensemble</title>
  <meta name="description" content="Découverte ouverte et distribuée de molécules anti-vieillissement : CPU (criblage 3D Vina), GPU (dynamique moléculaire 37 °C OpenMM) et Agents IA (audit &amp; chimie médicinale)." />
  <meta property="og:title" content="OpenAgingDock — Résoudre le vieillissement ensemble" />
  <meta property="og:description" content="Prêtez votre GPU, votre CPU ou votre Agent IA pour accélérer la recherche ouverte contre le vieillissement humain." />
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
      <h1>OpenAgingDock — Résoudre le vieillissement ensemble</h1>
      <div class="sub">Découverte ouverte de molécules anti-vieillissement · CPU (criblage 3D) · GPU (dynamique moléculaire 37 °C) · Agents IA (audit &amp; design)</div>
    </div>
    <div class="header-right">
      <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()" title="Voir les contributeurs actifs en direct">
        <span class="live-dot idle" id="liveDot"></span>
        <span id="livePillText">Connexion au Desk…</span>
      </button>
      <button type="button" class="lb-pill" onclick="scrollToLeaderboard()">🏆 Classement</button>
      <div class="sub" id="updatedAt"></div>
    </div>
  </header>
  <div class="wrap">
    <div class="live-panel" id="liveNodesPanel">
      <div class="live-panel-head">
        <strong style="font-size:13.5px">Contributeurs actifs (20 dernières minutes)</strong>
        <span class="sub" id="livePanelSummary"></span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th>Contributeur</th>
              <th>Mode</th>
              <th class="col-hide-md">Machine / Modèle</th>
              <th>Cible &amp; Shard</th>
              <th class="col-hide-md">Dockings session</th>
              <th>Dernier signal</th>
            </tr>
          </thead>
          <tbody id="liveNodesBody"></tbody>
        </table>
      </div>
    </div>
    <div class="disclaimer">
      <span><strong>⚠️ Hypothèses <em>in silico</em> uniquement</strong> — Les scores 3D sont des prédictions physiques, pas une preuve d'efficacité. Pipeline ouvert en 4 étapes :</span>
      <span class="ladder">
        <span class="step-chip">1. 💻 CPU · Candidat 3D</span> →
        <span class="step-chip">2. 🎮 GPU · Stabilité 37 °C (MD)</span> →
        <span class="step-chip">3. 🤖 Agent IA · Audit &amp; Design</span> →
        <span class="step-chip">4. 🧪 Wet-Lab · IC50 expérimental</span>
      </span>
    </div>
    <div class="join-box">
      <div class="join-top">
        <div style="font-size:13px;font-weight:600;color:#e2e8f0">⚡ Rejoindre la recherche en 10 secondes — 100 % anonyme par défaut :</div>
        <div class="join-tabs">
          <button type="button" class="join-tab active" data-join="agent" onclick="setJoinMode('agent')">🤖 Via mon IA (Recommandé)</button>
          <button type="button" class="join-tab" data-join="pc" onclick="setJoinMode('pc')">⚡ Commande directe (Terminal)</button>
          <a class="join-link" href="join.txt" target="_blank" style="margin-left:6px">Guide (join.txt)</a>
        </div>
      </div>
      <div class="join-row">
        <div class="join-cmd" id="joinCmd"></div>
        <button type="button" class="btn-copy" id="copyBtn" onclick="copyJoinCmd()">Copier pour mon IA</button>
      </div>
      <div class="handle-row">
        <input type="text" class="handle-input" id="joinHandle" maxlength="32" placeholder="🏆 Pseudo ou @GitHub pour les points (optionnel)" oninput="renderJoinBox()" />
        <span class="sub-mini" id="osSwitchWrap" style="margin-top:0"></span>
      </div>
      <div class="join-note" id="joinNote"></div>
    </div>
    <div class="stats" id="summaryStats"></div>
    <div class="tabs" id="targetTabs"></div>
    <div class="grid">
      <div class="panel">
        <h2 id="targetTitle"></h2>
        <div class="rationale" id="targetRationale"></div>
        <div class="badges" id="targetBadges"></div>
        <div class="filter-bar">
          <div class="filter-chips" id="filterChips">
            <button type="button" class="f-chip active" data-filter="all" onclick="setFilter('all')">Tous <span class="f-count" id="fc-all"></span></button>
            <button type="button" class="f-chip" data-filter="gpu" onclick="setFilter('gpu')">🎮 Validés GPU <span class="f-count" id="fc-gpu"></span></button>
            <button type="button" class="f-chip" data-filter="audited" onclick="setFilter('audited')">Audités IA <span class="f-count" id="fc-audited"></span></button>
            <button type="button" class="f-chip" data-filter="ai" onclick="setFilter('ai')">🤖 Design IA <span class="f-count" id="fc-ai"></span></button>
            <button type="button" class="f-chip" data-filter="broadhub" onclick="setFilter('broadhub')">Médicaments <span class="f-count" id="fc-broadhub"></span></button>
            <button type="button" class="f-chip" data-filter="chembl" onclick="setFilter('chembl')">Catalogue <span class="f-count" id="fc-chembl"></span></button>
          </div>
          <input type="search" class="search-input" id="molSearch" placeholder="Rechercher molécule ou source…" oninput="onSearchInput()" />
        </div>
        <div class="table-wrap" id="hitsTableWrap">
          <table>
            <thead>
              <tr>
                <th class="col-mol">Molécule</th>
                <th class="col-phase col-hide-md">Phase</th>
                <th class="col-score" title="Affinité consensus Vina (kcal/mol)">Score</th>
                <th class="col-tanim col-hide-md" title="Tanimoto max vs actifs ChEMBL">Tanim.</th>
                <th class="col-qed col-hide-md">QED</th>
                <th class="col-status">Statut</th>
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
        <h2>Visualiseur 3D de la poche catalytique</h2>
        <div id="viewer3d"></div>
        <div class="pose-meta" id="poseMeta">Clique sur une molécule avec vue 3D pour l'inspecter dans la poche.</div>
      </div>
    </div>
    <div class="panel lb-panel" id="wetlabSection">
      <div class="live-panel-head">
        <h2 style="margin:0">🧪 Financer les vrais tests Wet-Lab (Sponsors &amp; Mécénat Open-Science)</h2>
        <a class="btn-copy" href="https://github.com/MrZaow/open-aging-dock/issues/new?title=Sponsoring+Wet-Lab" target="_blank" rel="noopener noreferrer" style="text-decoration:none">+ Sponsoriser un test labo →</a>
      </div>
      <div class="sub" style="margin-top:0">100 % des données, poses 3D et résultats expérimentaux (positifs comme négatifs) sont publiés en open-source. Zéro vente de compléments : les sponsors financent directement les essais indépendants en CRO.</div>
      <div class="wetlab-grid">
        <div class="wetlab-tier">
          <div class="wetlab-price">~200 € · Sponsor Longévité</div>
          <div style="font-size:12.5px;color:var(--text);font-weight:600">1 test automatisé sur <em>C. elegans</em></div>
          <div class="sub-mini">Mesure de survie réelle sur organisme entier pour 1 molécule prioritaire + logo sur l'observatoire.</div>
        </div>
        <div class="wetlab-tier">
          <div class="wetlab-price">~1 200 € · Sponsor Enzymologie CRO</div>
          <div style="font-size:12.5px;color:var(--text);font-weight:600">1 courbe dose-réponse <em>IC50</em> humaine (8 points)</div>
          <div class="sub-mini">Validation biochimique en laboratoire indépendant (ex. 15-PGDH recombinante sur <code>losmapimod</code> ou <code>CHEMBL114536</code>) + facture et données brutes publiées.</div>
        </div>
      </div>
    </div>
    <div class="panel lb-panel" id="leaderboardSection">
      <div class="live-panel-head">
        <h2 style="margin:0">🏆 Classement des contributeurs (Live + Vérifiés)</h2>
        <span class="sub" id="lbSummary">Chargement du classement…</span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Contributeur</th>
              <th>Mode</th>
              <th class="col-hide-md">Machine / Cœurs</th>
              <th>Contributions (CPU · GPU · IA)</th>
              <th>Points</th>
              <th class="col-hide-md">Dernier signal</th>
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
        <strong id="dossierTitle" style="font-size:15px">Dossier d'audit IA</strong>
        <button type="button" class="modal-close" onclick="closeDossier()" aria-label="Fermer">✕</button>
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
let activeFilter = "all";
let currentPage = 1;
let pageSize = 15;
let selectedPoseId = "";
let viewer = null;
let lastLeaderboard = null;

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
  return "https://mrzaow.github.io/open-aging-dock";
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
      btn = "Copier (PowerShell Windows)";
      if (osWrap) osWrap.innerHTML = `Détecté : Windows · <button type="button" class="os-switch" onclick="toggleJoinOs()">Passer sur Mac / Linux</button>`;
    } else {
      cmd = handle ? `curl -sSL ${base}/join.sh | OAD_NODE="${handle}" bash` : `curl -sSL ${base}/join.sh | bash`;
      btn = "Copier (Terminal Mac / Linux)";
      if (osWrap) osWrap.innerHTML = `Détecté : Mac / Linux · <button type="button" class="os-switch" onclick="toggleJoinOs()">Passer sur Windows</button>`;
    }
    note = "1 seule commande · Détecte automatiquement GPU (NVIDIA / AMD / Mac Apple Silicon) + CPU en basse priorité · 0 compte · Ctrl+C pour arrêter.";
  } else {
    cmd = handle ? `Read ${base}/join.txt and follow it. Handle: ${handle}` : `Read ${base}/join.txt and follow it.`;
    btn = "Copier pour mon IA";
    note = "Colle dans Claude Code, Antigravity, Codex, Cursor, ChatGPT ou Gemini : ton IA gère tout (audits IA 0 install, ou prêt CPU/GPU sécurisé en te demandant avant).";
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
  if (sec < 60) return `il y a ${sec}s`;
  if (sec < 3600) return `il y a ${Math.round(sec / 60)} min`;
  return `il y a ${Math.round(sec / 3600)} h`;
}

function deskHeaders() {
  const headers = { "apikey": OAD_DESK_KEY, "Content-Type": "application/json" };
  if (OAD_DESK_KEY.startsWith("eyJ")) headers["Authorization"] = "Bearer " + OAD_DESK_KEY;
  return headers;
}

async function refreshLiveStatus() {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  const tbody = document.getElementById("liveNodesBody");
  const summaryEl = document.getElementById("livePanelSummary");
  if (!OAD_DESK_URL || !OAD_DESK_KEY) {
    pillText.textContent = "Desk hors-ligne";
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
    if (lbResp.ok) {
      lastLeaderboard = await lbResp.json();
      renderSummaryStats();
      renderLeaderboard();
    }
    const total = st.active_total || 0;
    const cores = st.total_cores || 0;
    const agents = st.active_agent || 0;
    const cpuNodes = st.active_cpu || 0;
    if (total === 0) {
      dot.classList.add("idle");
      pillText.textContent = "0 nœud actif — sois le premier à rejoindre !";
      summaryEl.textContent = "Aucun contributeur connecté ces 20 dernières minutes";
      tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">Aucun PC ou agent actif pour le moment. Lance une commande ci-dessous pour apparaître ici en quelques secondes.</td></tr>`;
    } else {
      dot.classList.remove("idle");
      const parts = [`${total} actif${total > 1 ? 's' : ''} en direct`];
      if (cores > 0) parts.push(`${cores} cœurs CPU`);
      if (agents > 0) parts.push(`${agents} agent${agents > 1 ? 's' : ''} IA`);
      pillText.textContent = parts.join(" · ");
      summaryEl.textContent = `${cpuNodes} CPU · ${agents} Agent(s) · ${st.pending_submissions || 0} soumission(s) Desk`;
      tbody.innerHTML = (st.nodes || []).map(n => {
        const mode = ["cpu", "agent", "gpu"].includes(n.mode) ? n.mode : "cpu";
        const machine = mode === "agent"
          ? [n.agent_tool || "Agent IA", n.model].filter(Boolean).join(" · ")
          : `${n.os || "-"} ${n.arch || ""} (${n.cores || 0} cœurs)`.trim();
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
  } catch (_err) {
    dot.classList.add("idle");
    pillText.textContent = "Statut live indisponible";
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
    summaryEl.textContent = "En attente des premiers contributeurs";
    tbody.innerHTML = `<tr><td colspan="7" style="color:var(--muted)">Aucun contributeur enregistré pour l'instant.</td></tr>`;
    return;
  }
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const pending = lastLeaderboard ? (lastLeaderboard.pending_submissions || 0) : 0;
  summaryEl.textContent = `${items.length} contributeur(s) · ${deskDocked.toLocaleString()} dockings · ${deskGpu} GPU MD · ${deskAudits} audits Desk · ${pending} en attente CI`;
  tbody.innerHTML = items.map((c, idx) => {
    const mode = ["cpu", "agent", "gpu"].includes(c.mode) ? c.mode : "cpu";
    const statusDot = `<span class="live-dot ${c.active ? '' : 'idle'}" style="display:inline-block;margin-right:6px"></span>`;
    const mach = [c.os || "-", c.cores ? `${c.cores} cœurs` : ""].filter(Boolean).join(" · ");
    const parts = [];
    if (c.docked_count > 0) parts.push(`${c.docked_count.toLocaleString()} dock`);
    const pTotal = Math.max(c.verified_subs || 0, c.pearls_desk || 0);
    if (pTotal > 0) parts.push(`${pTotal} perles`);
    if (c.gpu_md_count > 0) parts.push(`${c.gpu_md_count} GPU MD`);
    if (c.audits_count > 0) parts.push(`${c.audits_count} audits IA`);
    const contribStr = parts.length ? parts.join(" · ") : "0 contribution";
    return `<tr>
      <td>${idx + 1}</td>
      <td>${statusDot}${formatContributorName(c.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(mach)}</td>
      <td>${escHtml(contribStr)}</td>
      <td><strong>${(c.points || 0).toLocaleString()} pts</strong></td>
      <td class="col-hide-md" style="color:var(--muted)">${c.active ? "En ligne" : formatAgo(c.last_seen_at)}</td>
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
  const dockedSub = deskDocked > 0 ? `<div class="sub-mini">${deskDocked.toLocaleString()} live via Desk</div>` : "";
  const pearlsSub = pending > 0 ? `<div class="sub-mini">+ ${pending.toLocaleString()} en file CI</div>` : "";
  const gpuStatic = s.total_gpu_validated ?? 0;
  const gpuDisplay = Math.max(gpuStatic, deskGpu);
  const gpuSub = deskGpu > gpuStatic ? `<div class="sub-mini">+${(deskGpu - gpuStatic).toLocaleString()} en attente sync</div>` : "";
  const audStatic = s.total_audited ?? 0;
  const audDisplay = Math.max(audStatic, deskAudits);
  const audSub = deskAudits > 0 ? `<div class="sub-mini">${deskAudits.toLocaleString()} via Desk HTTP</div>` : "";

  document.getElementById("summaryStats").innerHTML = [
    ["Dockings 3D réalisés", dockedDisplay.toLocaleString(), dockedSub],
    ["Candidats 3D vérifiés", (s.total_pearls || 0).toLocaleString(), pearlsSub],
    ["Validés GPU (MD 37 °C)", gpuDisplay.toLocaleString(), gpuSub],
    ["Dossiers audités IA", audDisplay.toLocaleString(), audSub],
    ["Cibles validées (AUROC ≥ 0,70)", valLabel, ""]
  ].map(([k,v,sub]) => `<div class="stat"><div class="k">${k}</div><div class="v">${v}</div>${sub}</div>`).join("");
}

function init() {
  setJoinMode("agent");
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = "Mis à jour : " + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderSummaryStats();
  renderLeaderboard();

  const params = new URLSearchParams(window.location.search);
  const reqTarget = params.get("target");
  const reqMol = params.get("mol");
  let startIdx = 0;
  if (reqTarget) {
    const foundIdx = DATA.targets.findIndex(t => t.target_id === reqTarget);
    if (foundIdx >= 0) startIdx = foundIdx;
  }
  renderTabs();
  selectTarget(startIdx, reqMol || "");
}

function renderTabs() {
  const el = document.getElementById("targetTabs");
  el.innerHTML = DATA.targets.map((t, i) => {
    const pil = t.pillar ? `<span class="pillar-tag">[${escHtml(t.pillar)}]</span>` : "";
    return `<button class="tab ${i===activeTargetIdx?'active':''}" onclick="selectTarget(${i})">${pil}${escHtml(t.gene)} (${escHtml(t.target_id)}) — ${t.docked_count} dockés</button>`;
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
  let pill = `<span class="pill s1">STAGE 1</span>`;
  if (row.audit_verdict === "PROMISING_NOVEL") {
    pill = `<span class="pill audit-ok">AUDITÉ IA · PROMETTEUR</span>`;
  } else if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") {
    pill = `<span class="pill audit-rej">AUDITÉ IA · ÉCARTÉ</span>`;
  } else if (row.audit_verdict) {
    pill = `<span class="pill audit-other">AUDITÉ IA</span>`;
  } else {
    const st = String(row.status || "");
    if (st === "CANDIDAT_3D" || st === "PASS_PEARL" || st === "PEARL") {
      pill = `<span class="pill cand3d">CANDIDAT 3D</span>`;
    } else if (st === "PASS_STRONG_HIT") {
      pill = `<span class="pill hit">HIT FORT 3D</span>`;
    } else if (st.startsWith("FAIL_")) {
      pill = `<span class="pill fail">ÉCHEC STAGE 2</span>`;
    }
  }
  const hasDossier = !!(DATA.dossiers && DATA.dossiers[row.id]);
  if (hasDossier) {
    pill += `<button type="button" class="btn-mini" onclick="event.stopPropagation(); openDossier('${escHtml(row.id)}')">📄 Dossier</button>`;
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
      pill += `<span class="pill md-bad">🎮 MD${deepTxt} INSTABLE${rmsdTxt}</span>`;
    }
  }
  return pill;
}

function renderTable() {
  const t = DATA.targets[activeTargetIdx];
  if (!t) return;
  const allRows = getSortedRows(t);
  updateFilterCounts(allRows);
  const rows = allRows.filter(rowMatchesFilter);
  const tbody = document.getElementById("hitsBody");
  const summaryEl = document.getElementById("tableSummary");
  const pagerEl = document.getElementById("tablePager");
  if (rows.length === 0) {
    tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">Aucune molécule ne correspond à ce filtre.</td></tr>`;
    if (summaryEl) summaryEl.textContent = "0 candidat";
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
    return `<tr class="${has3d ? 'clickable' : ''} ${sel}" data-row-id="${escHtml(row.id)}" onclick="showPose('${escHtml(t.target_id)}','${escHtml(row.id)}',true)">
      <td><span class="mol-name">${escHtml(row.name)}</span><span class="mol-sub" title="${escHtml(row.source)}">${escHtml(row.source)}</span></td>
      <td class="col-hide-md">${escHtml(row.phase || '-')}</td>
      <td class="num-col"><strong>${sc}</strong></td>
      <td class="num-col col-hide-md">${row.max_tanimoto ?? '-'}</td>
      <td class="num-col col-hide-md">${row.qed ?? '-'}</td>
      <td><div class="status-cell">${getStatusPill(row)}</div></td>
    </tr>`;
  }).join("");
  if (summaryEl) {
    summaryEl.textContent = `Affichage ${startIdx + 1}–${startIdx + pageRows.length} sur ${rows.length} candidat${rows.length > 1 ? 's' : ''}`;
  }
  if (pagerEl) {
    pagerEl.innerHTML = `
      <button type="button" class="pager-btn" onclick="setPage(${currentPage - 1})" ${currentPage <= 1 ? 'disabled' : ''}>← Préc.</button>
      <span>Page ${currentPage} / ${totalPages}</span>
      <button type="button" class="pager-btn" onclick="setPage(${currentPage + 1})" ${currentPage >= totalPages ? 'disabled' : ''}>Suiv. →</button>
      <span class="pager-sep"></span>
      <button type="button" class="pager-btn ${pageSize === 15 ? 'active' : ''}" onclick="setPageSize(15)">15</button>
      <button type="button" class="pager-btn ${pageSize === 30 ? 'active' : ''}" onclick="setPageSize(30)">30</button>
      <button type="button" class="pager-btn ${pageSize === 0 ? 'active' : ''}" onclick="setPageSize(0)">Tous</button>
    `;
  }
}

function selectTarget(idx, requestedMol = "") {
  activeTargetIdx = idx;
  currentPage = 1;
  renderTabs();
  const t = DATA.targets[idx];
  document.getElementById("targetTitle").textContent = `${t.name} [${t.uniprot}]`;
  document.getElementById("targetRationale").textContent = t.aging_rationale;
  const benchBadge = t.benchmark_passed
    ? `<span class="badge ok">Benchmark VALIDÉ · AUROC : ${t.auroc ?? '-'}</span>`
    : `<span class="badge warn">Benchmark BLOQUÉ (&lt; 0,70) · AUROC : ${t.auroc ?? 'en cours'}</span>`;
  document.getElementById("targetBadges").innerHTML = `
    ${benchBadge}
    <span class="badge ${t.benchmark_passed ? 'ok' : 'warn'}">EF10% : ${t.ef10 ?? '-'}x</span>
    <span class="badge">Seuil Candidat 3D (Q25 actifs) : ${t.pearl_cutoff} kcal/mol</span>
    <span class="badge">Actifs ChEMBL : ${t.n_known_actives}</span>
  `;

  const allRows = getSortedRows(t);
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
    showPose(t.target_id, targetPose.id);
  } else {
    renderReceptorOnly(t);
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
  document.getElementById("poseMeta").textContent = "Aucune pose 3D disponible pour cette cible pour le moment.";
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

  const confSpan = confLabel ? ` | Conformation : <code>${escHtml(confLabel)}</code>` : "";
  const auditLine = row.audit_verdict
    ? `<br>Audit IA : <code>${escHtml(row.audit_verdict)}</code> — ${escHtml(row.audit_reason || '')}`
    : '';
  const reps = Number(row.md_replicates || 1);
  const mdRunTxt = reps > 1 ? `${reps}×${row.md_ps || 100} ps` : `${row.md_ps || 50} ps`;
  const mdStdTxt = (reps > 1 && row.md_rmsd_std_A !== undefined && row.md_rmsd_std_A !== null) ? ` ± ${row.md_rmsd_std_A}` : "";
  const mdDeTxt = (row.md_interaction_kcal !== undefined && row.md_interaction_kcal !== null) ? ` · ΔE OBC2 <code>${row.md_interaction_kcal} kcal/mol</code>` : "";
  const mdConfTxt = row.md_conformation ? ` · ${escHtml(row.md_conformation)}` : "";
  const mdLine = row.md_verdict
    ? `<br>Validation GPU MD (310 K, ${mdRunTxt}${mdConfTxt}, ${escHtml(row.md_platform || 'GPU')}) : <code>${escHtml(row.md_verdict)}</code> · RMSD moyen <code>${row.md_rmsd_mean_A}${mdStdTxt} Å</code> · persistance contacts <code>${row.md_persistence_pct}%</code>${mdDeTxt}`
    : '';
  const dossierBtn = (DATA.dossiers && DATA.dossiers[poseId])
    ? `<button type="button" class="btn-mini" onclick="openDossier('${escHtml(poseId)}')">📄 Lire le dossier d'audit IA</button>`
    : '';
  document.getElementById("poseMeta").innerHTML = `
    <strong>${escHtml(row.name)}</strong> (${escHtml(row.phase || '-')}) — Score : <code>${row.consensus_kcal ?? row.score_kcal} kcal/mol</code> |
    Tanimoto max ChEMBL : <code>${row.max_tanimoto ?? '-'}</code> |
    Contacts : <code>${row.contacts || '-'}</code> (polaires : <code>${row.polar || '-'}</code>)${confSpan}<br>
    Résidus : <code>${escHtml(row.residues || 'calcul en Stage 2')}</code>
    ${auditLine}${mdLine}<br>
    SMILES : <code>${escHtml(row.smiles)}</code>
    <div class="pose-actions">
      <button type="button" class="btn-mini" id="sharePoseBtn" onclick="sharePoseLink('${escHtml(tid)}','${escHtml(poseId)}')">🔗 Partager cette pose 3D</button>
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
        btn.textContent = "Lien copié ✓";
        setTimeout(() => { btn.textContent = "🔗 Partager cette pose 3D"; }, 1800);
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
      btn.textContent = "Copié ✓";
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
    parser = argparse.ArgumentParser(description="Build OpenAgingDock static 3D observatory.")
    parser.add_argument("--html-only", action="store_true", help="Regenerate only docs/index.html without touching data.json/site_data.js.")
    args = parser.parse_args()
    if args.html_only:
        write_index_html()
    else:
        build_site()
    print(f"[site] Built {DOCS_DIR / 'index.html'}")


if __name__ == "__main__":
    main()

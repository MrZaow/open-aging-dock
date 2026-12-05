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

try:
    from desk_client import fetch_target_totals, get_desk_config
except Exception:
    from desk_client import get_desk_config

    def fetch_target_totals() -> dict[str, dict]:
        return {}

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
    try:
        desk_target_totals = fetch_target_totals()
    except Exception:
        desk_target_totals = {}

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
        desk_tid_docked = int((desk_target_totals.get(tid) or {}).get("docked_total") or 0)
        docked_cnt = max(docked_cnt, desk_tid_docked, len(pearls))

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

    # Perpetual 4-tier AI queue: primary_audit -> red_team_audit -> de_novo_design -> target_unblock
    tasks_out: list[dict] = []
    for c in interleaved[:25]:
        tasks_out.append({
            "task_key": f"primary_audit:{c['id']}",
            "task_type": "primary_audit",
            **c,
        })

    red_team_pool: list[tuple[int, float, dict]] = []
    design_pool: list[tuple[int, float, dict]] = []
    for t in targets_out:
        if not t.get("benchmark_passed"):
            continue
        tid = t["target_id"]
        for p in t.get("pearls", []):
            av = p.get("audit_verdict")
            sc = float(p.get("consensus_kcal") if p.get("consensus_kcal") is not None else 0.0)
            if av in ("PROMISING_NOVEL", "UNCERTAIN_NEEDS_DATA"):
                red_team_pool.append((
                    0 if av == "PROMISING_NOVEL" else 1,
                    sc,
                    {
                        "task_key": f"red_team_audit:{p['id']}",
                        "task_type": "red_team_audit",
                        "candidate_id": p["id"],
                        "target_id": tid,
                        "target_name": t["name"],
                        "mol_id": p["mol_id"],
                        "name": p["name"],
                        "smiles": p["smiles"],
                        "prior_verdict": av,
                        "prior_reason": p.get("audit_reason", ""),
                        "consensus_kcal": p.get("consensus_kcal"),
                        "md_verdict": p.get("md_verdict"),
                        "md_rmsd_mean_A": p.get("md_rmsd_mean_A"),
                    },
                ))
            if av in ("REJECTED_CLINICAL_SAFETY", "UNCERTAIN_NEEDS_DATA"):
                design_pool.append((
                    0 if p.get("md_verdict") == "STABLE_BINDER" else 1,
                    sc,
                    {
                        "task_key": f"de_novo_design:{p['id']}",
                        "task_type": "de_novo_design",
                        "parent_id": p["id"],
                        "target_id": tid,
                        "target_name": t["name"],
                        "target_chembl_id": t["chembl_target_id"],
                        "pearl_cutoff_kcal": t.get("pearl_cutoff"),
                        "parent_name": p["name"],
                        "parent_smiles": p["smiles"],
                        "parent_consensus_kcal": p.get("consensus_kcal"),
                        "residues": p.get("residues", ""),
                        "flaw_to_fix": p.get("audit_reason", ""),
                    },
                ))

    red_team_pool.sort(key=lambda x: (x[0], x[1]))
    design_pool.sort(key=lambda x: (x[0], x[1]))
    tasks_out.extend(x[2] for x in red_team_pool[:15])
    tasks_out.extend(x[2] for x in design_pool[:15])

    for t in targets_out:
        if t.get("benchmark_passed"):
            continue
        tasks_out.append({
            "task_key": f"target_unblock:{t['target_id']}",
            "task_type": "target_unblock",
            "target_id": t["target_id"],
            "target_name": t["name"],
            "gene": t["gene"],
            "uniprot": t["uniprot"],
            "chembl_target_id": t["chembl_target_id"],
            "auroc": t.get("auroc"),
            "ef10": t.get("ef10"),
            "n_known_actives": t.get("n_known_actives"),
            "current_conformations": [c.get("pdb_id") for c in t.get("conformations", [])],
        })

    next_tasks_payload = {
        "generated_at_utc": payload["generated_at_utc"],
        "total_tasks": len(tasks_out),
        "tier_counts": {
            "primary_audit": sum(1 for x in tasks_out if x["task_type"] == "primary_audit"),
            "red_team_audit": sum(1 for x in tasks_out if x["task_type"] == "red_team_audit"),
            "de_novo_design": sum(1 for x in tasks_out if x["task_type"] == "de_novo_design"),
            "target_unblock": sum(1 for x in tasks_out if x["task_type"] == "target_unblock"),
        },
        "desk_url": desk_url,
        "desk_key": desk_key,
        "endpoints": {
            "claim_task": f"{desk_url}/rest/v1/rpc/oad_claim_ai_task",
            "submit_audit": f"{desk_url}/rest/v1/rpc/oad_submit_audit",
            "submit_design": f"{desk_url}/rest/v1/rpc/oad_submit_design",
            "submit_task_report": f"{desk_url}/rest/v1/rpc/oad_submit_task_report",
            "heartbeat": f"{desk_url}/rest/v1/rpc/oad_heartbeat",
        },
        "tasks": tasks_out,
    }
    (DOCS_DIR / "next_tasks.json").write_text(json.dumps(next_tasks_payload, indent=2), encoding="utf-8")

    write_index_html()



def _render_nav(active_page: str) -> str:
    cls = lambda p: ' class="active"' if active_page == p else ""
    cls_wet = "btn-primary nav-btn active" if active_page == "wetlab" else "btn-primary nav-btn"
    cls_mob = lambda p: ' class="active"' if active_page == p else ""
    return f"""  <nav class="nav">
    <div class="nav-inner">
      <a class="brand" href="./">
        <svg viewBox="0 0 36 36" fill="none" aria-hidden="true">
          <path d="M29.9 13.8A13 13 0 1 1 25.4 7.7" stroke="#111827" stroke-width="2.2" stroke-linecap="round"/>
          <polygon points="18,11.6 23.5,14.8 23.5,21.2 18,24.4 12.5,21.2 12.5,14.8" stroke="#111827" stroke-width="1.75" stroke-linejoin="round"/>
          <circle cx="18" cy="18" r="2.9" stroke="#059669" stroke-width="1.4"/>
          <circle cx="28.3" cy="10.2" r="2.6" fill="#059669"/>
        </svg>
        <span>OpenAgingLab</span>
      </a>
      <div class="nav-links">
        <a href="observatory.html"{cls("observatory")} data-i18n="navObservatory">Observatory</a>
        <a href="results.html"{cls("results")} data-i18n="navResults">Results</a>
        <a href="method.html"{cls("method")} data-i18n="navMethod">Method</a>
        <a href="./#contribute" data-i18n="navContribute">Contribute</a>
      </div>
      <div class="header-right">
        <a class="{cls_wet}" href="wetlab.html" data-i18n="navWetlab">For Research Labs</a>
        <div class="lang-toggle" id="langToggle" role="group" aria-label="Language">
          <button type="button" class="lang-btn" data-lang="en" onclick="setLang('en')">EN</button>
          <button type="button" class="lang-btn" data-lang="fr" onclick="setLang('fr')">FR</button>
        </div>
      </div>
    </div>
    <div class="mobile-nav">
      <a href="./"{cls_mob("home")} data-i18n="navHome">Home</a>
      <a href="observatory.html"{cls_mob("observatory")} data-i18n="navObservatory">Observatory</a>
      <a href="results.html"{cls_mob("results")} data-i18n="navResults">Results</a>
      <a href="method.html"{cls_mob("method")} data-i18n="navMethod">Method</a>
      <a href="./#contribute" data-i18n="navContribute">Contribute</a>
      <a href="wetlab.html"{cls_mob("wetlab")} data-i18n="navWetlabShort">For Labs</a>
    </div>
  </nav>"""


def _render_footer() -> str:
    return """    <footer class="site-footer">
      <div style="display:inline-flex;align-items:center;gap:8px">
        <img src="logo.svg" alt="OpenAgingLab logo" width="22" height="22" />
        <strong style="color:var(--text)">OpenAgingLab</strong> · <span data-i18n="footerTag">Open-source computational &amp; AI longevity lab</span>
      </div>
      <div class="footer-links">
        <a href="./" data-i18n="navHome">Home</a>
        <a href="observatory.html" data-i18n="navObservatory">Observatory</a>
        <a href="results.html" data-i18n="navResults">Results</a>
        <a href="method.html" data-i18n="navMethod">Method</a>
        <a href="./#contribute" data-i18n="navContribute">Contribute</a>
        <a href="wetlab.html" data-i18n="navWetlabShort">For Labs</a>
        <a href="mailto:contact@openaginglab.org">contact@openaginglab.org</a>
        <a href="https://github.com/MrZaow/open-aging-dock" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="join.txt" target="_blank">join.txt</a>
      </div>
    </footer>"""


def _render_dossier_modal() -> str:
    return """  <div class="modal-backdrop" id="dossierModal" onclick="if(event.target===this) closeDossier()">
    <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="dossierTitle">
      <div class="modal-head">
        <strong id="dossierTitle" style="font-size:15px">AI Audit Dossier</strong>
        <button type="button" class="modal-close" onclick="closeDossier()" aria-label="Close">✕</button>
      </div>
      <div class="modal-body" id="dossierBody"></div>
    </div>
  </div>"""


_COMMON_CSS = r"""    :root {
      --bg:#F9F9F6;
      --card:#FFFFFF;
      --surface-alt:#F3F4F0;
      --border:#E5E7EB;
      --border-strong:#D1D5DB;
      --text:#111827;
      --text-2:#374151;
      --muted:#6B7280;
      --accent:#059669;
      --accent-dark:#047857;
      --accent-soft:#ECFDF5;
      --accent-border:#A7F3D0;
      --indigo:#4F46E5;
      --indigo-soft:#EEF2FF;
      --indigo-border:#C7D2FE;
      --warn:#B45309;
      --warn-soft:#FFFBEB;
      --warn-border:#FDE68A;
      --bad:#B91C1C;
      --bad-soft:#FEF2F2;
      --bad-border:#FECACA;
      --sans:'Inter',system-ui,-apple-system,sans-serif;
      --serif:'Newsreader',Georgia,serif;
      --mono:'JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,monospace;
    }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    html, body { margin:0; background:var(--bg); color:var(--text); font-family:var(--sans); -webkit-font-smoothing:antialiased; overflow-x:clip; -webkit-tap-highlight-color:rgba(5,150,105,.15); }
    .h-scroll { width:100%; overflow-x:auto; -webkit-overflow-scrolling:touch; }
    code, .mono { font-family:var(--mono); }
    code { background:var(--surface-alt); border:1px solid var(--border); padding:1px 6px; border-radius:5px; font-size:11.5px; color:#1F2937; }
    .sub { color:var(--muted); font-size:13px; line-height:1.5; }
    .sub-mini { color:var(--muted); font-size:11.5px; margin-top:4px; line-height:1.45; }
    .wrap { max-width:1280px; margin:0 auto; padding:24px 28px 48px; }

    /* Sticky Editorial Topbar */
    .nav { position:sticky; top:0; z-index:80; background:rgba(249,249,246,.94); backdrop-filter:blur(12px); border-bottom:1px solid var(--border); }
    .nav-inner { max-width:1280px; margin:0 auto; padding:11px 28px; display:flex; justify-content:space-between; align-items:center; gap:16px; flex-wrap:wrap; }
    .brand { display:inline-flex; align-items:center; gap:10px; text-decoration:none; color:var(--text); font-weight:700; font-size:16.5px; letter-spacing:-0.02em; flex-shrink:0; }
    .brand svg { width:28px; height:28px; flex-shrink:0; }
    .nav-links { display:flex; align-items:center; gap:22px; flex-wrap:wrap; }
    .nav-links a { color:var(--text-2); text-decoration:none; font-size:13.5px; font-weight:500; transition:color .15s; }
    .nav-links a:hover, .nav-links a.active { color:var(--accent-dark); font-weight:600; }
    .header-right { display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
    .nav-btn { padding:6px 13px !important; font-size:12.5px !important; border-radius:9px !important; }
    .mobile-nav { display:none; border-top:1px solid var(--border); padding:7px 14px; gap:14px; overflow-x:auto; background:rgba(249,249,246,.98); }
    .mobile-nav a { color:var(--text-2); text-decoration:none; font-size:12.5px; font-weight:500; white-space:nowrap; }
    .mobile-nav a.active { color:var(--accent-dark); font-weight:700; }

    .btn-primary { display:inline-flex; align-items:center; justify-content:center; gap:7px; background:var(--accent-dark); color:#FFFFFF; border:1px solid var(--accent-dark); border-radius:10px; padding:10px 18px; font-size:13.5px; font-weight:600; cursor:pointer; text-decoration:none; transition:background .15s; white-space:nowrap; }
    .btn-primary:hover { background:#065F46; }
    .btn-primary.active { box-shadow:0 0 0 2px #A7F3D0; }
    .btn-secondary { display:inline-flex; align-items:center; justify-content:center; gap:7px; background:var(--card); color:var(--text); border:1px solid var(--border-strong); border-radius:10px; padding:10px 16px; font-size:13.5px; font-weight:600; cursor:pointer; text-decoration:none; transition:background .15s, border-color .15s; white-space:nowrap; }
    .btn-secondary:hover { background:var(--surface-alt); border-color:#9CA3AF; }
    .btn-mini { display:inline-flex; align-items:center; gap:4px; background:var(--card); border:1px solid var(--border-strong); color:var(--text-2); border-radius:7px; padding:4px 9px; font-size:11.5px; font-weight:600; cursor:pointer; text-decoration:none; vertical-align:middle; transition:border-color .15s, color .15s, background .15s; white-space:nowrap; }
    .btn-mini:hover { background:var(--accent-soft); border-color:var(--accent); color:var(--accent-dark); }

    .lang-toggle { display:inline-flex; background:var(--surface-alt); border:1px solid var(--border); border-radius:999px; padding:2px; gap:2px; }
    .lang-btn { background:transparent; border:0; color:var(--muted); border-radius:999px; padding:4px 9px; font-size:11.5px; font-weight:700; cursor:pointer; }
    .lang-btn.active { background:var(--card); color:var(--text); box-shadow:0 1px 2px rgba(17,24,39,.08); }

    .live-pill { display:inline-flex; align-items:center; gap:7px; background:var(--accent-soft); border:1px solid var(--accent-border); color:#065F46; border-radius:999px; padding:4px 11px; font-size:11.5px; font-weight:600; cursor:pointer; transition:background .15s, border-color .15s; }
    .live-pill:hover { background:#D1FAE5; border-color:#6EE7B7; }
    .live-dot { width:8px; height:8px; border-radius:50%; background:#10B981; box-shadow:0 0 0 0 rgba(16,185,129,.6); animation:oadPulse 2s infinite; flex-shrink:0; }
    .live-dot.idle { background:#9CA3AF; animation:none; box-shadow:none; }
    @keyframes oadPulse { 0%{box-shadow:0 0 0 0 rgba(16,185,129,.55)} 70%{box-shadow:0 0 0 6px rgba(16,185,129,0)} 100%{box-shadow:0 0 0 0 rgba(16,185,129,0)} }

    /* Page Banner (Subpages) */
    .page-head { padding:14px 0 22px; border-bottom:1px solid var(--border); margin-bottom:22px; display:flex; justify-content:space-between; align-items:flex-end; gap:16px; flex-wrap:wrap; }
    .hero-eyebrow { display:inline-flex; align-items:center; gap:7px; font-family:var(--mono); font-size:11px; font-weight:600; color:var(--accent-dark); background:var(--accent-soft); border:1px solid var(--accent-border); padding:4px 11px; border-radius:999px; }
    .page-head h1 { margin:10px 0 8px; font-family:var(--serif); font-weight:500; font-size:clamp(30px, 3.8vw, 44px); line-height:1.08; letter-spacing:-0.025em; }
    .page-head h1 em { font-style:italic; color:var(--accent-dark); font-weight:500; }
    .page-lead { font-size:15px; line-height:1.6; color:var(--text-2); margin:0; max-width:740px; }

    /* Home Split Hero */
    .hero { display:grid; grid-template-columns:1.18fr 0.82fr; gap:34px; align-items:center; padding:22px 0 20px; }
    .hero-pills { display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin-bottom:14px; }
    .hero h1 { margin:0 0 14px; font-family:var(--serif); font-weight:500; font-size:clamp(34px, 4.3vw, 54px); line-height:1.05; letter-spacing:-0.025em; color:var(--text); }
    .hero h1 em { font-style:italic; color:var(--accent-dark); font-weight:500; }
    .hero-sub { font-size:15.5px; line-height:1.6; color:var(--text-2); margin:0 0 18px; max-width:590px; }
    .hero-join { margin-bottom:10px; scroll-margin-top:88px; }
    .join-tabs { display:flex; gap:6px; flex-wrap:wrap; align-items:center; margin-bottom:8px; }
    .join-tab { background:var(--surface-alt); border:1px solid var(--border); color:var(--text-2); border-radius:8px; padding:7px 12px; font-size:12.5px; font-weight:600; cursor:pointer; }
    .join-tab.active { background:var(--text); border-color:var(--text); color:#FFFFFF; }
    .hero-cmd-bar { display:flex; align-items:stretch; background:var(--card); border:1px solid var(--border-strong); border-radius:11px; overflow:hidden; box-shadow:0 4px 16px rgba(17,24,39,.05); }
    .hero-cmd-text { flex:1; min-width:0; padding:12px 14px; font-family:var(--mono); font-size:12.5px; color:var(--text); white-space:pre-wrap; overflow-wrap:anywhere; word-break:break-word; display:flex; align-items:center; background:#FFFFFF; }
    .hero-cmd-btn { background:var(--accent-dark); border:0; color:#FFFFFF; padding:12px 18px; font-size:13px; font-weight:600; cursor:pointer; white-space:nowrap; flex-shrink:0; transition:background .15s; }
    .hero-cmd-btn:hover { background:#065F46; }
    .join-note { color:var(--muted); font-size:12.5px; margin-top:8px; line-height:1.5; }
    .hero-meta-row { display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-top:9px; }
    .handle-input { background:var(--bg); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:6px 10px; font-size:12px; min-width:200px; flex:0 1 250px; }
    .handle-input:focus { outline:none; border-color:var(--accent); background:var(--card); }
    .os-switch { background:none; border:0; color:var(--accent-dark); cursor:pointer; font-size:12px; font-weight:600; padding:0; text-decoration:underline; }
    .join-link { color:var(--indigo); font-size:12.5px; text-decoration:none; font-weight:600; }
    .join-link:hover { text-decoration:underline; }
    .hero-fin-link { font-size:12.5px; font-weight:600; color:var(--accent-dark); text-decoration:none; margin-left:auto; }
    .hero-fin-link:hover { text-decoration:underline; }

    .hero-3d-card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:12px; box-shadow:0 12px 32px rgba(17,24,39,.05); }
    #heroViewer3d { width:100%; height:345px; position:relative; border-radius:12px; overflow:hidden; border:1px solid var(--border); background:#F3F7F6; }
    .hero-3d-foot { display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; padding:10px 4px 2px; font-size:12px; color:var(--muted); }
    .hero-3d-foot strong { color:var(--text); font-size:12.5px; }

    .hero-strip { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; padding:12px 16px; background:var(--card); border:1px solid var(--border); border-radius:12px; margin-bottom:22px; font-size:12px; color:var(--text-2); }
    .ladder { display:inline-flex; gap:6px; align-items:center; flex-wrap:wrap; }
    .step-chip { background:var(--surface-alt); border:1px solid var(--border); border-radius:6px; padding:3px 8px; font-size:11px; font-weight:600; color:var(--text-2); }
    .strip-cta { color:var(--accent-dark); font-weight:600; text-decoration:none; white-space:nowrap; font-size:12px; }
    .strip-cta:hover { text-decoration:underline; }

    .live-panel { background:var(--card); border:1px solid var(--border-strong); border-radius:12px; padding:16px 18px; margin-bottom:20px; display:none; box-shadow:0 8px 24px rgba(17,24,39,.05); }
    .live-panel.open { display:block; }
    .live-panel-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; gap:10px; flex-wrap:wrap; }

    /* KPI Strip & Campaigns */
    .stats { display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:12px; margin-bottom:24px; }
    .stat { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:15px 18px; }
    .stat .k { color:var(--muted); font-size:11px; font-weight:600; letter-spacing:0.04em; text-transform:uppercase; }
    .stat .v { font-family:var(--mono); font-size:24px; font-weight:600; margin-top:6px; color:var(--text); letter-spacing:-0.02em; }

    .campaigns-grid { display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:24px; }
    .camp-card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:20px 22px; display:flex; flex-direction:column; gap:10px; }
    .camp-top { display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; }
    .camp-card h2 { margin:0; font-family:var(--serif); font-weight:500; font-size:23px; letter-spacing:-0.015em; }
    .camp-card p { margin:0; font-size:13.5px; line-height:1.58; color:var(--text-2); }
    .camp-meta { display:flex; flex-wrap:wrap; gap:6px; }
    .camp-actions { display:flex; flex-wrap:wrap; gap:8px; margin-top:auto; padding-top:6px; }

    .sec-head { display:flex; justify-content:space-between; align-items:flex-end; gap:12px; flex-wrap:wrap; margin-bottom:12px; }
    .sec-title { margin:0; font-family:var(--serif); font-weight:500; font-size:25px; letter-spacing:-0.015em; color:var(--text); }

    /* Finalists & Reports */
    .finalists-panel { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:22px; margin-bottom:22px; }
    .benchmark-strip { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px; background:var(--accent-soft); border:1px solid var(--accent-border); color:#065F46; border-radius:10px; padding:10px 14px; font-size:12.5px; margin:12px 0 16px; }
    .benchmark-strip code { background:#FFFFFF; border-color:#A7F3D0; color:#065F46; }
    .finalists-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:14px; }
    .fin-card { background:var(--bg); border:1px solid var(--border); border-radius:12px; padding:16px; display:flex; flex-direction:column; gap:9px; min-width:0; }
    .fin-card:hover { border-color:var(--border-strong); box-shadow:0 4px 14px rgba(17,24,39,.04); }
    .fin-top { display:flex; justify-content:space-between; align-items:flex-start; gap:8px; }
    .fin-title { font-size:15px; font-weight:700; color:var(--text); overflow-wrap:anywhere; }
    .fin-role { font-size:10.5px; font-weight:700; padding:3px 8px; border-radius:999px; background:var(--surface-alt); color:var(--text-2); border:1px solid var(--border); white-space:nowrap; }
    .fin-role.ai { background:var(--indigo-soft); color:var(--indigo); border-color:var(--indigo-border); }
    .fin-role.drug { background:var(--accent-soft); color:var(--accent-dark); border-color:var(--accent-border); }
    .fin-desc { font-size:12.5px; color:var(--text-2); line-height:1.5; }
    .fin-metrics { display:flex; flex-wrap:wrap; gap:5px; }
    .fin-chip { font-family:var(--mono); font-size:11px; padding:3px 8px; border-radius:6px; background:var(--card); border:1px solid var(--border); color:var(--text-2); font-variant-numeric:tabular-nums; }
    .fin-chip.ok { background:var(--accent-soft); border-color:var(--accent-border); color:#065F46; font-weight:600; }
    .fin-chip.ai { background:var(--indigo-soft); border-color:var(--indigo-border); color:#3730A3; font-weight:600; }
    .fin-chip.warn { background:var(--warn-soft); border-color:var(--warn-border); color:#92400E; font-weight:600; }
    .fin-steps { font-size:11.5px; color:var(--muted); }
    .fin-actions { display:flex; flex-wrap:wrap; gap:6px; margin-top:auto; padding-top:4px; }

    .reports-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:12px; margin-top:12px; }
    .report-link-card { display:flex; flex-direction:column; gap:6px; background:var(--bg); border:1px solid var(--border); border-radius:12px; padding:14px 16px; text-decoration:none; color:var(--text); transition:border-color .15s, background .15s; }
    .report-link-card:hover { border-color:var(--accent); background:var(--accent-soft); }
    .report-link-card strong { font-size:13.5px; color:var(--text); }
    .report-link-card span { font-size:12px; color:var(--text-2); line-height:1.45; }

    /* Observatory */
    .tabs { display:flex; gap:8px; margin-bottom:14px; flex-wrap:wrap; }
    .tab { background:var(--card); border:1px solid var(--border); color:var(--text-2); padding:8px 14px; border-radius:9px; cursor:pointer; font-weight:600; font-size:12.5px; transition:border-color .15s, background .15s; }
    .tab:hover { border-color:var(--border-strong); background:var(--surface-alt); }
    .tab.active { border-color:var(--accent-dark); background:var(--accent-soft); color:#065F46; }
    .grid { display:grid; grid-template-columns: 1.15fr 0.85fr; gap:18px; align-items:start; }
    @media (max-width: 1000px) { .grid { grid-template-columns: 1fr; } }
    .panel { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:18px 20px; min-width:0; margin-bottom:20px; }
    .viewer-panel { position:sticky; top:74px; scroll-margin-top:80px; }
    @media (max-width: 1000px) { .viewer-panel { position:static; } }
    .panel h2 { margin:0 0 8px; font-size:17px; font-weight:700; color:var(--text); }
    .rationale { color:var(--text-2); font-size:13px; line-height:1.5; margin-bottom:12px; }
    .badges { display:flex; gap:7px; flex-wrap:wrap; margin-bottom:12px; }
    .badge { font-family:var(--mono); font-size:11.5px; padding:4px 10px; border-radius:999px; border:1px solid var(--border); background:var(--surface-alt); color:var(--text-2); }
    .badge.ok { background:var(--accent-soft); border-color:var(--accent-border); color:#065F46; font-weight:600; }
    .badge.warn { background:var(--warn-soft); border-color:var(--warn-border); color:var(--warn); font-weight:600; }
    .filter-bar { display:flex; flex-wrap:wrap; gap:8px; align-items:center; justify-content:space-between; margin-bottom:10px; }
    .filter-chips { display:flex; gap:6px; flex-wrap:wrap; }
    .f-chip { background:var(--surface-alt); border:1px solid var(--border); color:var(--text-2); border-radius:8px; padding:5px 10px; font-size:11.5px; font-weight:600; cursor:pointer; }
    .f-chip.active { background:var(--text); border-color:var(--text); color:#FFFFFF; }
    .f-count { opacity:.75; font-size:10.5px; margin-left:3px; font-variant-numeric:tabular-nums; }
    .search-input { background:var(--bg); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:6px 10px; font-size:12.5px; min-width:215px; flex:0 1 240px; }
    .search-input:focus { outline:none; border-color:var(--accent); background:var(--card); }
    .table-wrap { max-height:480px; overflow-y:auto; overflow-x:hidden; border:1px solid var(--border); border-radius:10px; background:var(--card); scrollbar-width:thin; scrollbar-color:#D1D5DB #F3F4F0; }
    .table-wrap table { width:100%; table-layout:fixed; border-collapse:collapse; font-size:12.5px; }
    .table-wrap thead th { position:sticky; top:0; background:var(--surface-alt); z-index:2; border-bottom:1px solid var(--border-strong); padding:9px 8px; font-size:11px; text-transform:uppercase; letter-spacing:0.03em; white-space:nowrap; }
    .table-wrap th.col-mol { width:25%; }
    .table-wrap th.col-phase { width:9%; }
    .table-wrap th.col-score { width:11%; }
    .table-wrap th.col-tanim { width:10%; }
    .table-wrap th.col-qed { width:8%; }
    .table-wrap th.col-status { width:37%; }
    .table-wrap tbody td { padding:8px 8px; border-bottom:1px solid var(--border); vertical-align:middle; overflow-wrap:anywhere; }
    .table-wrap tbody tr:last-child td { border-bottom:0; }
    .num-col { font-family:var(--mono); font-variant-numeric:tabular-nums; white-space:nowrap; }
    .mol-name { font-weight:700; white-space:normal; overflow-wrap:anywhere; line-height:1.25; display:block; color:var(--text); }
    .mol-sub { display:block; color:var(--muted); font-size:11px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:100%; margin-top:2px; }
    .status-cell { display:flex; flex-wrap:wrap; gap:4px; align-items:center; }
    .status-cell .pill { white-space:normal; line-height:1.25; max-width:100%; overflow-wrap:anywhere; font-size:10.5px; padding:2px 6px; }
    .status-cell .pill.md-ok, .status-cell .pill.md-warn, .status-cell .pill.md-bad, .status-cell .btn-mini { margin-left:0; }
    .table-footer { display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; margin-top:10px; padding-top:8px; border-top:1px solid var(--border); font-size:12px; color:var(--muted); }
    .pager { display:flex; gap:6px; align-items:center; flex-wrap:wrap; }
    .pager-btn { background:var(--card); border:1px solid var(--border-strong); color:var(--text-2); border-radius:7px; padding:4px 10px; font-size:11.5px; font-weight:600; cursor:pointer; }
    .pager-btn:hover:not(:disabled) { border-color:var(--accent); background:var(--accent-soft); color:var(--accent-dark); }
    .pager-btn:disabled { opacity:.4; cursor:not-allowed; }
    .pager-btn.active { background:var(--text); border-color:var(--text); color:#FFFFFF; }
    .pager-sep { width:1px; height:16px; background:var(--border); margin:0 2px; }

    table { width:100%; border-collapse:collapse; font-size:12.5px; }
    th, td { text-align:left; padding:8px 8px; border-bottom:1px solid var(--border); overflow-wrap:anywhere; }
    th { color:var(--muted); font-weight:600; font-size:11.5px; }
    tr.clickable { cursor:pointer; }
    tr.clickable:hover { background:#F8FAFC; }
    tr.selected { background:var(--accent-soft); }
    .pill { display:inline-block; padding:2px 7px; border-radius:6px; font-size:11px; font-weight:600; white-space:nowrap; }
    .pill.audit-ok { background:var(--accent-soft); color:#065F46; border:1px solid var(--accent-border); }
    .pill.audit-rej { background:var(--bad-soft); color:var(--bad); border:1px solid var(--bad-border); }
    .pill.audit-other { background:var(--indigo-soft); color:var(--indigo); border:1px solid var(--indigo-border); }
    .pill.cand3d { background:var(--accent-soft); color:#065F46; border:1px solid var(--accent-border); }
    .pill.hit { background:#EFF6FF; color:#1D4ED8; border:1px solid #BFDBFE; }
    .pill.fail { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); }
    .pill.s1 { background:var(--surface-alt); color:var(--text-2); border:1px solid var(--border); }
    .pill.md-ok { background:var(--accent-soft); color:#065F46; border:1px solid var(--accent-border); margin-left:4px; }
    .pill.md-warn { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); margin-left:4px; }
    .pill.md-bad { background:var(--bad-soft); color:var(--bad); border:1px solid var(--bad-border); margin-left:4px; }
    .pillar-tag { font-size:10.5px; color:var(--indigo); font-weight:600; margin-right:5px; }

    #viewer3d { width:100%; height:440px; position:relative; border-radius:12px; overflow:hidden; border:1px solid var(--border); background:#F3F7F6; }
    .pose-meta { margin-top:10px; font-size:12px; color:var(--text-2); line-height:1.6; word-break:break-word; }
    .pose-actions { display:flex; gap:8px; flex-wrap:wrap; margin-top:8px; }
    .mode-badge { display:inline-block; padding:2px 8px; border-radius:6px; font-size:11px; font-weight:700; text-transform:uppercase; }
    .mode-cpu { background:#EFF6FF; color:#1D4ED8; border:1px solid #BFDBFE; }
    .mode-agent { background:var(--indigo-soft); color:var(--indigo); border:1px solid var(--indigo-border); }
    .mode-gpu { background:var(--accent-soft); color:var(--accent-dark); border:1px solid var(--accent-border); }
    .gh-handle { color:var(--indigo); text-decoration:none; font-weight:700; }
    .gh-handle:hover { text-decoration:underline; }

    .cta-box { background:var(--card); border:1px solid var(--border-strong); border-radius:16px; padding:20px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; margin-top:8px; }

    /* Modal */
    .modal-backdrop { position:fixed; inset:0; background:rgba(17,24,39,.55); backdrop-filter:blur(4px); display:none; align-items:center; justify-content:center; padding:20px; z-index:999; }
    .modal-backdrop.open { display:flex; }
    .modal-card { background:var(--card); border:1px solid var(--border-strong); border-radius:16px; max-width:860px; width:100%; max-height:85vh; display:flex; flex-direction:column; box-shadow:0 24px 64px rgba(17,24,39,.22); }
    .modal-head { padding:15px 20px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; gap:10px; }
    .modal-close { background:var(--surface-alt); border:1px solid var(--border); color:var(--text); border-radius:8px; padding:5px 10px; font-size:14px; cursor:pointer; }
    .modal-close:hover { background:var(--border); }
    .modal-body { padding:20px 24px; overflow-y:auto; font-size:13.5px; line-height:1.65; color:var(--text-2); }
    .modal-body h1, .modal-body h2, .modal-body h3 { color:var(--text); font-family:var(--serif); margin:16px 0 8px; }
    .modal-body hr { border:0; border-top:1px solid var(--border); margin:14px 0; }
    .modal-body ul { padding-left:20px; margin:6px 0; }
    .modal-body a { color:var(--indigo); }
    .modal-body table { margin:10px 0; background:var(--bg); border:1px solid var(--border); border-radius:8px; overflow:hidden; }

    /* Footer */
    .site-footer { margin-top:34px; padding-top:20px; border-top:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; font-size:12.5px; color:var(--muted); }
    .footer-links { display:flex; flex-wrap:wrap; gap:16px; align-items:center; }
    .footer-links a { color:var(--text-2); text-decoration:none; font-weight:500; }
    .footer-links a:hover { color:var(--accent-dark); text-decoration:underline; }

    @media (max-width: 960px) {
      .hero { grid-template-columns:1fr; gap:20px; padding:14px 0 20px; }
      .campaigns-grid { grid-template-columns:1fr; }
      .nav-links { display:none; }
      .mobile-nav { display:flex; }
    }
    @media (max-width: 780px) {
      .col-hide-md { display:none; }
      .table-wrap th.col-mol { width:38%; }
      .table-wrap th.col-score { width:17%; }
      .table-wrap th.col-status { width:45%; }
    }
    @media (max-width: 720px) {
      .nav-inner { padding:10px 14px; gap:8px; }
      .wrap { padding:14px 12px 32px; }
      .panel, .finalists-panel, .camp-card { padding:14px; border-radius:12px; }
      .header-right { gap:6px; }
      .nav-btn { padding:5px 10px !important; font-size:11.5px !important; }
      #heroViewer3d { height:240px; }
      .hero-cmd-bar { flex-direction:column; }
      .hero-cmd-text { font-size:11.5px; padding:10px 12px; }
      .hero-cmd-btn { width:100%; min-height:42px; }
      .hero-fin-link { margin-left:0; }
      .hero-strip { padding:11px 12px; }
      .handle-input { min-width:0; width:100%; flex:1 1 100%; font-size:16px; padding:8px 11px; }
      .stats { grid-template-columns:repeat(2, minmax(0, 1fr)); gap:8px; margin-bottom:16px; }
      .stat { padding:11px 12px; }
      .stat .k { font-size:10px; }
      .stat .v { font-size:20px; }
      .stat:last-child:nth-child(odd) { grid-column:1 / -1; }
      .filter-bar { flex-direction:column; align-items:stretch; gap:8px; }
      .search-input { min-width:0; width:100%; flex:1 1 auto; font-size:16px; padding:8px 11px; }
      .table-wrap { max-height:380px; }
      .mol-sub { max-width:100%; white-space:normal; }
      .finalists-grid { grid-template-columns:1fr; }
      .table-wrap tbody td, .table-wrap thead th { padding:7px 5px; font-size:12px; }
      .pager-btn { min-height:34px; padding:5px 10px; }
      #viewer3d { height:300px; }
      .modal-backdrop { padding:8px; }
      .modal-card { max-height:92dvh; border-radius:12px; }
      .modal-head { padding:12px 14px; }
      .modal-body { padding:14px; font-size:13px; overflow-wrap:anywhere; }
      .modal-body table { font-size:11.5px; }
      .modal-close { min-width:36px; min-height:36px; }
    }

    /* Minimalist Homepage Layout */
    .hero-clean { max-width:740px; margin:38px auto 32px; text-align:center; }
    .hero-clean h1 { font-family:var(--serif); font-weight:500; font-size:clamp(34px, 5vw, 50px); line-height:1.08; letter-spacing:-0.025em; margin:16px 0 12px; color:var(--text); }
    .hero-clean h1 em { font-style:italic; color:var(--accent-dark); font-weight:500; }
    .hero-clean .hero-sub { font-size:15.5px; line-height:1.6; color:var(--text-2); margin:0 auto 24px; max-width:560px; }
    .hero-join-clean { max-width:640px; margin:0 auto; text-align:left; background:var(--card); border:1px solid var(--border); border-radius:14px; padding:12px 14px; box-shadow:0 4px 20px rgba(17,24,39,.04); }
    .join-head { display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:10px; }
    .seg-track { display:inline-flex; flex-wrap:wrap; gap:2px; background:var(--surface-alt); border:1px solid var(--border); border-radius:10px; padding:3px; }
    .seg-btn { background:transparent; border:0; color:var(--text-2); border-radius:7px; padding:6px 12px; font-size:12.5px; font-weight:600; cursor:pointer; transition:background .12s, color .12s, box-shadow .12s; white-space:nowrap; }
    .seg-btn:hover { color:var(--text); }
    .seg-btn.active { background:#FFFFFF; color:var(--text); box-shadow:0 1px 3px rgba(17,24,39,.10), 0 0 0 1px rgba(17,24,39,.05); }
    .join-foot { display:flex; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap; margin-top:8px; }
    .join-foot .join-note { margin-top:0; flex:1 1 auto; }
    .opt-select { background:var(--bg); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:5px 8px; font-size:12px; font-weight:600; cursor:pointer; }
    .join-pc-opts { display:inline-flex; gap:6px; flex-wrap:wrap; align-items:center; }
    .adv-toggle { background:transparent; border:0; color:var(--muted); font-size:12px; font-weight:600; cursor:pointer; padding:4px 8px; border-radius:7px; }
    .adv-toggle:hover { color:var(--text); background:var(--surface-alt); }
    .join-options { display:none; flex-wrap:wrap; align-items:center; gap:10px; margin-top:10px; padding-top:10px; border-top:1px solid var(--border); }
    .join-options.open { display:flex; }
    .kpi-strip { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:16px; max-width:960px; margin:0 auto 38px; padding:18px 8px; border-top:1px solid var(--border); border-bottom:1px solid var(--border); text-align:center; }
    .kpi-num { font-family:var(--serif); font-size:28px; font-weight:500; color:var(--text); font-variant-numeric:tabular-nums; line-height:1.15; }
    .kpi-label { font-size:12px; color:var(--muted); margin-top:4px; }
    .campaigns-3 { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:16px; max-width:1060px; margin:0 auto 28px; }
    .camp-card-clean { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 22px; display:flex; flex-direction:column; justify-content:space-between; gap:12px; transition:border-color .15s; }
    .camp-card-clean:hover { border-color:var(--border-strong); }
    .camp-card-clean h2 { margin:0; font-family:var(--serif); font-weight:500; font-size:22px; letter-spacing:-0.015em; color:var(--text); }
    .camp-card-clean p { margin:0; font-size:13.5px; color:var(--text-2); line-height:1.5; }
    .camp-stat { font-family:var(--mono); font-size:11.5px; color:var(--muted); }
    .camp-link { color:var(--accent-dark); font-weight:600; font-size:13.5px; text-decoration:none; align-self:flex-start; }
    .camp-link:hover { text-decoration:underline; }
    .lb-wrap { max-width:1060px; margin:0 auto 20px; }
    .lb-bar { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; background:var(--card); border:1px solid var(--border); border-radius:12px; padding:12px 16px; font-size:13px; color:var(--text-2); }
    .lb-drawer { display:none; margin-top:10px; }
    .lb-drawer.open { display:block; }
    .wetlab-strip { max-width:1060px; margin:0 auto 10px; padding:12px 4px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; font-size:13.5px; color:var(--text-2); }
    @media (max-width: 900px) { .campaigns-3 { grid-template-columns:1fr; } }
    @media (max-width: 700px) {
      .hero-clean { margin:20px auto 24px; }
      .kpi-strip { grid-template-columns:repeat(2, minmax(0, 1fr)); gap:14px 10px; padding:14px 4px; margin-bottom:26px; }
      .kpi-num { font-size:24px; }
    }

    /* Observatory Plain-Language Viewer Card */
    .pose-legend { display:flex; flex-wrap:wrap; align-items:center; gap:10px; font-size:11.5px; color:var(--muted); margin-bottom:10px; padding-bottom:8px; border-bottom:1px solid var(--border); }
    .leg-item { display:inline-flex; align-items:center; gap:5px; }
    .leg-dot { width:8px; height:8px; border-radius:50%; display:inline-block; flex-shrink:0; }
    .pose-title-row { display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:8px; }
    .pose-title-row strong { font-size:15px; color:var(--text); }
    .pose-cards { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:8px; margin:8px 0 10px; }
    .pose-card { background:var(--surface-alt); border:1px solid var(--border); border-radius:10px; padding:8px 10px; }
    .pose-card.ok { background:var(--accent-soft); border-color:var(--accent-border); }
    .pose-card.warn { background:var(--warn-soft); border-color:var(--warn-border); }
    .pose-card.bad { background:var(--bad-soft); border-color:var(--bad-border); }
    .pose-card-k { font-size:10.5px; text-transform:uppercase; letter-spacing:0.03em; color:var(--muted); font-weight:600; }
    .pose-card-v { font-size:12.5px; font-weight:700; color:var(--text); margin-top:2px; line-height:1.25; }
    .pose-card-sub { font-family:var(--mono); font-size:11px; color:var(--text-2); margin-top:3px; }
    .pose-audit-box { font-size:12.5px; line-height:1.45; color:var(--text-2); background:var(--bg); border:1px solid var(--border); border-radius:9px; padding:8px 10px; margin-bottom:10px; }
    .pose-details { margin-top:10px; border:1px solid var(--border); border-radius:10px; background:var(--bg); padding:8px 11px; font-size:12px; }
    .pose-details summary { cursor:pointer; font-weight:600; color:var(--text-2); }
    .pose-tech { margin-top:8px; line-height:1.6; color:var(--text-2); overflow-wrap:anywhere; }
    @media (max-width: 600px) { .pose-cards { grid-template-columns:1fr; } }

    /* Lab-Ready Packs & Honest Negative Benchmarks */
    .lab-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:14px; margin-top:14px; }
    .lab-card { background:var(--bg); border:1px solid var(--border); border-radius:12px; padding:15px 16px; display:flex; flex-direction:column; gap:10px; }
    .lab-card-head { display:flex; align-items:flex-start; justify-content:space-between; gap:8px; flex-wrap:wrap; }
    .lab-card-head strong { font-size:15.5px; color:var(--text); }
    .lab-target-tag { font-family:var(--mono); font-size:11px; color:var(--muted); margin-top:2px; }
    .lab-status { font-size:11.5px; font-weight:600; padding:3px 9px; border-radius:999px; white-space:nowrap; }
    .lab-status.stock { background:var(--accent-soft); color:var(--accent-dark); border:1px solid var(--accent-border); }
    .lab-status.custom { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); }
    .lab-kv { display:flex; flex-direction:column; gap:7px; font-size:12.5px; line-height:1.48; color:var(--text-2); }
    .lab-kv-row strong { color:var(--text); font-weight:600; }
    .lab-kv-row code { font-size:11px; overflow-wrap:anywhere; }
    .lab-actions { display:flex; gap:8px; flex-wrap:wrap; margin-top:auto; padding-top:6px; border-top:1px solid var(--border); }
    .lab-neg-box { margin-top:16px; background:var(--warn-soft); border:1px solid var(--warn-border); border-radius:12px; padding:14px 16px; }
    .lab-neg-title { font-size:14px; font-weight:700; color:var(--text); margin-bottom:4px; }
    .lab-neg-sub { font-size:12.5px; color:var(--text-2); line-height:1.5; margin-bottom:10px; }
    .lab-neg-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:8px; }
    .lab-neg-item { background:var(--card); border:1px solid var(--border); border-radius:9px; padding:9px 11px; text-decoration:none; color:var(--text); display:flex; flex-direction:column; gap:2px; font-size:12px; line-height:1.4; }
    .lab-neg-item:hover { border-color:var(--border-strong); }
    .lab-neg-item strong { color:var(--text); font-size:12.5px; }
    .lab-neg-item span { color:var(--text-2); }
    .pose-lab-box { background:var(--surface-alt); border:1px solid var(--border); border-radius:9px; padding:9px 11px; margin-bottom:10px; font-size:12px; line-height:1.45; color:var(--text-2); }
    .pose-lab-head { display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:4px; }
    .pose-lab-links { display:flex; gap:10px; flex-wrap:wrap; margin-top:5px; font-weight:600; }
    .pose-lab-links a { color:var(--accent-dark); text-decoration:none; }
    .pose-lab-links a:hover { text-decoration:underline; }
    .hero-actions { display:flex; align-items:center; justify-content:center; gap:12px; flex-wrap:wrap; margin-top:4px; }
    .contrib-panel { max-width:1060px; margin:0 auto 20px; background:var(--card); border:1px solid var(--border); border-radius:16px; padding:20px 22px; }
    .contrib-head { display:flex; align-items:flex-start; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:14px; }
    .contrib-head h2 { margin:0; font-family:var(--serif); font-weight:500; font-size:22px; letter-spacing:-0.015em; color:var(--text); }
    .contrib-sub { margin:4px 0 0; font-size:13.5px; color:var(--text-2); line-height:1.5; }
    .contrib-panel .hero-join-clean { max-width:none; margin:0; box-shadow:none; background:var(--bg); }
    .contrib-panel .live-pill { margin:0; }
    .bench-table-wrap { margin-top:12px; overflow-x:auto; border:1px solid var(--border); border-radius:12px; background:var(--card); }
    .bench-table { width:100%; border-collapse:collapse; font-size:12.5px; min-width:680px; }
    .bench-table th, .bench-table td { padding:10px 12px; text-align:left; border-bottom:1px solid var(--border); vertical-align:top; line-height:1.45; }
    .bench-table th { font-size:11px; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); background:var(--surface-alt); font-weight:700; }
    .bench-table tr:last-child td { border-bottom:none; }
    @media (max-width: 960px) { .lab-grid { grid-template-columns:1fr; } .lab-neg-grid { grid-template-columns:1fr; } }"""


_COMMON_JS = r"""const DATA = window.OAD_DATA;
const OAD_DESK_URL = __OAD_DESK_URL__;
const OAD_DESK_KEY = __OAD_DESK_KEY__;
let activeLang = (() => {
  try {
    const saved = localStorage.getItem("oad_lang");
    if (saved === "en" || saved === "fr") return saved;
  } catch (_e) {}
  return /^fr/i.test(navigator.language || "") ? "fr" : "en";
})();

const COMMON_I18N = {
  en: {
    navHome: "Home",
    navObservatory: "Observatory",
    navResults: "Results",
    navMethod: "Method",
    navContribute: "Contribute",
    navWetlab: "For Research Labs",
    navWetlabShort: "For Labs",
    footerTag: "Open-source computational & AI longevity lab",
    updatedPrefix: "Updated: ",
    copied: "Copied ✓",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 Read AI Audit Dossier",
    btnSharePose: "🔗 Share 3D Pose"
  },
  fr: {
    navHome: "Accueil",
    navObservatory: "Observatoire",
    navResults: "Résultats",
    navMethod: "Méthode",
    navContribute: "Participer",
    navWetlab: "Pour les labos",
    navWetlabShort: "Labos",
    footerTag: "Laboratoire ouvert de chimie computationnelle & IA",
    updatedPrefix: "Mis à jour : ",
    copied: "Copié ✓",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 Lire le dossier d'audit IA",
    btnSharePose: "🔗 Partager cette pose 3D"
  }
};

function mergeI18n(pageDict) {
  return {
    en: Object.assign({}, COMMON_I18N.en, pageDict.en || {}),
    fr: Object.assign({}, COMMON_I18N.fr, pageDict.fr || {})
  };
}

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
  if (typeof onLangChanged === "function") onLangChanged();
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
    const cleanPath = window.location.pathname
      .replace(/\/(?:index|observatory|results|method|wetlab)\.html$/, "")
      .replace(/\/+$/, "");
    return window.location.origin + cleanPath;
  }
  return "https://openaginglab.org";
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

async function refreshTargetTotals() {
  if (!DATA || !OAD_DESK_URL || !OAD_DESK_KEY) return;
  try {
    const resp = await fetch(`${OAD_DESK_URL}/rest/v1/rpc/oad_target_totals`, {
      method: "POST",
      headers: deskHeaders(),
      body: "{}"
    });
    if (!resp.ok) return;
    const rows = await resp.json();
    if (!Array.isArray(rows)) return;
    const byTid = new Map(rows.map(r => [r.target_id, r]));
    let changed = false;
    for (const trg of DATA.targets || []) {
      const row = byTid.get(trg.target_id);
      if (row && (row.docked_total || 0) > (trg.docked_count || 0)) {
        trg.docked_count = row.docked_total;
        changed = true;
      }
    }
    if (DATA.summary && Array.isArray(DATA.targets)) {
      const sumTargets = DATA.targets.reduce((acc, trg) => acc + (trg.docked_count || 0), 0);
      if (sumTargets > (DATA.summary.total_docked || 0)) {
        DATA.summary.total_docked = sumTargets;
        changed = true;
      }
    }
    if (changed) {
      if (typeof renderTabs === "function") renderTabs();
      if (typeof renderCampaignLines === "function") renderCampaignLines();
      if (typeof renderNlrp3Card === "function") renderNlrp3Card();
      if (typeof renderNlrp3Summary === "function") renderNlrp3Summary();
      if (typeof renderSummaryStats === "function") renderSummaryStats();
    }
  } catch (_e) {}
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
  const el = document.getElementById("dossierModal");
  if (el) el.classList.remove("open");
}
window.addEventListener("keydown", e => { if (e.key === "Escape") closeDossier(); });"""


def _render_head(title: str, desc: str, canonical: str, og_type: str = "website", need_3dmol: bool = True, redirect_query: bool = False) -> str:
    redir = (
        '\n  <script>if(/[?&](target|mol)=/.test(location.search))location.replace("observatory.html"+location.search);</script>'
        if redirect_query else ""
    )
    tdmol = '\n  <script src="https://3Dmol.org/build/3Dmol-min.js"></script>' if need_3dmol else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <link rel="icon" type="image/svg+xml" href="favicon.svg" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="https://openaginglab.org/og-image.jpg" />
  <meta property="og:type" content="{og_type}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="https://openaginglab.org/og-image.jpg" />{redir}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet" />{tdmol}
  <script src="site_data.js"></script>
  <style>
{_COMMON_CSS}
  </style>
</head>"""


def _build_index_html() -> str:
    head = _render_head(
        "OpenAgingLab — Solve Aging Together (Open AI + GPU + CPU Drug Discovery)",
        "Open, distributed anti-aging molecule discovery: lend idle CPU (AutoDock Vina 3D screening), GPU (310 K OpenMM molecular dynamics), or AI Agents (scientific audit &amp; de novo design).",
        "https://openaginglab.org/",
        og_type="website",
        need_3dmol=False,
        redirect_query=True,
    )
    return head + "\n<body>\n" + _render_nav("home") + r"""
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

    <section class="hero-clean">
      <div class="hero-eyebrow" data-i18n="heroEyebrow">OPEN-SCIENCE LONGEVITY · AI + 3D PHYSICS</div>
      <h1 data-i18n-html="heroTitleHtml">Accelerating aging drug discovery — <em>in open science.</em></h1>
      <p class="hero-sub" data-i18n="heroSub">3D docking, Boltz-2 co-folding, and molecular dynamics packaged into wet-lab ready leads and honest benchmarks for research labs.</p>
      <div class="hero-actions">
        <a class="btn-primary" href="results.html#lab-ready" data-i18n="heroBtnLabs">For Research Labs · View Packs →</a>
        <a class="btn-secondary" href="#contribute" data-i18n="heroBtnContrib">Contribute (CPU · GPU · AI) ↓</a>
      </div>
    </section>

    <div class="kpi-strip" id="summaryStats"></div>

    <section class="campaigns-3" id="campaignsSection">
      <div class="camp-card-clean">
        <div style="display:flex;flex-direction:column;gap:10px">
          <div class="camp-top">
            <span class="hero-eyebrow" data-i18n="camp1Tag">15-PGDH · MUSCLE REGENERATION</span>
            <span class="badge ok" data-i18n="camp1Status">2 Finalists</span>
          </div>
          <h2>15-PGDH</h2>
          <p data-i18n="camp1Desc">Two candidates (losmapimod and novel non-BBB AI_PERI_08) passed 3D docking, 5 ns water MD, and Boltz-2 against SW033291.</p>
          <div class="camp-stat" id="pgdhLiveLine"></div>
        </div>
        <a class="camp-link" href="results.html#lab-ready" data-i18n="camp1Link">View lab-ready packs →</a>
      </div>

      <div class="camp-card-clean">
        <div style="display:flex;flex-direction:column;gap:10px">
          <div class="camp-top">
            <span class="hero-eyebrow" style="color:var(--indigo);background:var(--indigo-soft);border-color:var(--indigo-border)" data-i18n="camp2Tag">NLRP3 · INFLAMMAGING</span>
            <span class="badge ok" data-i18n="camp2Status">Active</span>
          </div>
          <h2>NLRP3</h2>
          <p data-i18n="camp2Desc">Calibrated on MCC950 (+ADP): CHEMBL125343 cleared Boltz-2 (61.7%) and 5 ns MD (marginal 5.20 Å tail); Wave 2 passed 0/8.</p>
          <div class="camp-stat" id="nlrp3LiveLine"></div>
        </div>
        <a class="camp-link" href="observatory.html?target=nlrp3" data-i18n="camp2Link">Explore in 3D →</a>
      </div>

      <div class="camp-card-clean">
        <div style="display:flex;flex-direction:column;gap:10px">
          <div class="camp-top">
            <span class="hero-eyebrow" style="color:var(--accent-dark);background:var(--accent-soft);border-color:var(--accent-border)" data-i18n="camp3Tag">CD38 · NAD+ &amp; METABOLISM</span>
            <span class="badge ok" data-i18n="camp3Status">1 Finalist</span>
          </div>
          <h2>CD38</h2>
          <p data-i18n="camp3Desc">Novel phthalazinone CD38_W3_02 passed Boltz-2 (63.3%, ~31 nM) and beat 78c in 5 ns explicit water MD (2.37 Å, 1.90 Å tail, 33 contacts).</p>
          <div class="camp-stat" id="cd38LiveLine"></div>
        </div>
        <a class="camp-link" href="results.html#lab-ready" data-i18n="camp3Link">View lab-ready pack →</a>
      </div>
    </section>

    <section class="contrib-panel" id="contribute">
      <div class="contrib-head">
        <div>
          <h2 data-i18n="contribTitle">Accelerate screening: lend your CPU, GPU, or AI agent</h2>
          <p class="contrib-sub" data-i18n="contribSub">Every node runs real 3D physics (Vina / OpenMM) or AI literature audits to feed open wet-lab ready dossiers.</p>
        </div>
        <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()" data-i18n-title="livePillTitle" title="View live active contributors">
          <span class="live-dot idle" id="liveDot"></span>
          <span id="livePillText">Connecting…</span>
        </button>
      </div>
      <div class="hero-join-clean" id="joinSection">
        <div class="join-head">
          <div class="seg-track" role="group" aria-label="Contribution mode">
            <button type="button" class="seg-btn active" data-mode="pc" onclick="setJoinMode('pc')" data-i18n="tabPc">💻 My computer</button>
            <button type="button" class="seg-btn" data-mode="agent" onclick="setJoinMode('agent')" data-i18n="tabAgent">🤖 My AI</button>
          </div>
        </div>
        <div class="hero-cmd-bar">
          <div class="hero-cmd-text" id="joinCmd"></div>
          <button type="button" class="hero-cmd-btn" id="copyBtn" onclick="copyJoinCmd()">Copy</button>
        </div>
        <div class="join-foot">
          <div class="join-note" id="joinNote"></div>
          <button type="button" class="adv-toggle" id="advToggleBtn" onclick="toggleJoinOptions()" data-i18n="optToggle">Options ▾</button>
        </div>
        <div class="join-options" id="joinOptions">
          <input type="text" class="handle-input" id="joinHandle" maxlength="32" data-i18n-placeholder="handlePlaceholder" placeholder="Handle or @GitHub (optional)" oninput="renderJoinBox()" />
          <span class="join-pc-opts" id="joinPcOpts">
            <select class="opt-select" id="joinLevelSelect" onchange="renderJoinBox()" aria-label="Intensity">
              <option value="light" data-i18n="optLvlLight">Light (25%)</option>
              <option value="balanced" selected data-i18n="optLvlBalanced">Balanced (50%)</option>
              <option value="max" data-i18n="optLvlMax">Max (80%)</option>
            </select>
            <select class="opt-select" id="joinHwSelect" onchange="renderJoinBox()" aria-label="Hardware">
              <option value="auto" selected data-i18n="optHwAuto">Auto CPU + GPU</option>
              <option value="cpu" data-i18n="optHwCpu">CPU only</option>
              <option value="gpu" data-i18n="optHwGpu">GPU only</option>
            </select>
          </span>
          <span class="sub-mini" id="osSwitchWrap" style="margin-top:0"></span>
          <a class="join-link" href="join.txt" target="_blank" style="margin-left:auto" data-i18n="guideLink">Guide (join.txt)</a>
        </div>
      </div>
    </section>

    <div class="lb-wrap">
      <div class="lb-bar">
        <span id="lbBarSummary" data-i18n="lbLoading">Loading contributor leaderboard…</span>
        <button type="button" class="btn-mini" id="lbToggleBtn" onclick="toggleLeaderboard()" data-i18n="lbShow">View leaderboard ▾</button>
      </div>
      <div class="lb-drawer" id="leaderboardDrawer">
        <section class="panel" id="leaderboardSection" style="margin-bottom:0">
          <div class="live-panel-head">
            <h2 style="margin:0;font-family:var(--serif);font-size:20px;font-weight:500" data-i18n="lbTitle">Contributor Leaderboard (Live + Verified)</h2>
            <span class="sub" id="lbSummary"></span>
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
        </section>
      </div>
    </div>

    <div class="wetlab-strip">
      <span data-i18n="wetlabLine">Working in an academic or hospital research lab? Propose your own aging target for free open screening.</span>
      <a class="camp-link" href="wetlab.html" data-i18n="ctaSponsorLab">For Research Labs →</a>
    </div>

""" + _render_footer() + r"""
  </div>

<script>
""" + _COMMON_JS + r"""
let activeJoinMode = "pc";
let activeJoinResource = "pc_both";
let activeJoinLevel = "balanced";
let detectedOs = /Windows/i.test(navigator.userAgent || "") ? "win" : "unix";
let lastLeaderboard = null;
let lastLiveStatus = null;

const I18N = mergeI18n({
  en: {
    livePillTitle: "View live active contributors",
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
    heroEyebrow: "OPEN-SCIENCE LONGEVITY · AI + 3D PHYSICS",
    heroTitleHtml: "Accelerating aging drug discovery — <em>in open science.</em>",
    heroSub: "3D docking, Boltz-2 co-folding, and molecular dynamics packaged into wet-lab ready leads and honest benchmarks for research labs.",
    heroBtnLabs: "For Research Labs · View Packs →",
    heroBtnContrib: "Contribute (CPU · GPU · AI) ↓",
    contribTitle: "Accelerate screening: lend your CPU, GPU, or AI agent",
    contribSub: "Every node runs real 3D physics (Vina / OpenMM) or AI literature audits to feed open wet-lab ready dossiers.",
    tabPc: "💻 My computer",
    tabAgent: "🤖 My AI",
    optLvlLight: "Light (25%)",
    optLvlBalanced: "Balanced (50%)",
    optLvlMax: "Max (80%)",
    optHwAuto: "Auto CPU + GPU",
    optHwCpu: "CPU only",
    optHwGpu: "GPU only",
    optToggle: "Options ▾",
    optToggleOpen: "Options ▴",
    guideLink: "Guide (join.txt)",
    handlePlaceholder: "Handle or @GitHub (optional)",
    camp1Tag: "15-PGDH · MUSCLE REGENERATION",
    camp1Status: "2 Finalists",
    camp1Desc: "Two candidates (losmapimod and novel non-BBB AI_PERI_08) passed 3D docking, 5 ns water MD, and Boltz-2 against SW033291.",
    camp1Link: "View lab-ready packs →",
    camp2Tag: "NLRP3 · INFLAMMAGING",
    camp2Status: "Active",
    camp2Desc: "Calibrated on MCC950 (+ADP): CHEMBL125343 cleared Boltz-2 (61.7%) and 5 ns MD (marginal 5.20 Å tail); Wave 2 passed 0/8.",
    camp2Link: "Explore in 3D →",
    camp3Tag: "CD38 · NAD+ & METABOLISM",
    camp3Status: "1 Finalist",
    camp3Desc: "Novel phthalazinone CD38_W3_02 passed Boltz-2 (63.3%, ~31 nM) and beat 78c in 5 ns explicit water MD (2.37 Å, 1.90 Å tail, 33 contacts).",
    camp3Link: "View lab-ready pack →",
    lbTitle: "Contributor Leaderboard (Live + Verified)",
    lbShow: "View leaderboard ▾",
    lbHide: "Hide leaderboard ▴",
    btnAgent: "Copy for my AI",
    noteAgent: "Paste into Claude Code, Antigravity, Codex, Cursor, ChatGPT, or Gemini — your AI handles the rest.",
    btnWin: "Copy (PowerShell)",
    btnUnix: "Copy (Mac / Linux)",
    notePc: "Auto-detects CPU/GPU · Safe 50% low-priority default · Targets routed automatically · Ctrl+C to stop.",
    detectedWin: "Windows",
    switchToUnix: "Switch to Mac/Linux",
    detectedUnix: "Mac / Linux",
    switchToWin: "Switch to Windows",
    deskOffline: "Desk offline",
    deskUnavail: "Live status unavailable",
    zeroActivePill: "Open network · Ready for a CPU, GPU, or AI node",
    zeroActiveSub: "No contributor connected in the last 20 minutes",
    zeroActiveRow: "No active PC or agent right now. Run a command above to appear here within seconds.",
    dockedKpi: "Molecules tested",
    pearlsKpi: "3D candidates",
    audKpi: "AI dossiers",
    targetsKpi: "Active targets",
    onlineLabel: "Online",
    lbLoading: "Loading contributors…",
    lbEmpty: "Waiting for contributors",
    lbEmptyRow: "No contributor recorded yet.",
    wetlabLine: "Working in an academic or hospital research lab? Propose your own aging target for free open screening.",
    ctaSponsorLab: "For Research Labs →"
  },
  fr: {
    livePillTitle: "Voir les contributeurs actifs en direct",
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
    heroEyebrow: "SCIENCE OUVERTE · IA & PHYSIQUE 3D",
    heroTitleHtml: "Accélérer la découverte sur le vieillissement — <em>en science ouverte.</em>",
    heroSub: "Docking 3D, co-folding Boltz-2 et dynamique moléculaire condensés en pistes prêtes-à-la-paillasse et benchmarks honnêtes pour les labos.",
    heroBtnLabs: "Pour les labos · Dossiers & Benchmarks →",
    heroBtnContrib: "Contribuer (CPU · GPU · IA) ↓",
    contribTitle: "Accélérer le criblage : prêtez votre CPU, GPU ou agent IA",
    contribSub: "Chaque nœud exécute de vraies simulations physiques (Vina / OpenMM) ou des audits IA pour alimenter ces dossiers ouverts.",
    tabPc: "💻 Mon ordinateur",
    tabAgent: "🤖 Mon IA",
    optLvlLight: "Doux (25 %)",
    optLvlBalanced: "Équilibré (50 %)",
    optLvlMax: "Max (80 %)",
    optHwAuto: "Auto CPU + GPU",
    optHwCpu: "CPU seul",
    optHwGpu: "GPU seul",
    optToggle: "Options ▾",
    optToggleOpen: "Options ▴",
    guideLink: "Guide (join.txt)",
    handlePlaceholder: "Pseudo ou @GitHub (optionnel)",
    camp1Tag: "15-PGDH · RÉGÉNÉRATION MUSCULAIRE",
    camp1Status: "2 finalistes",
    camp1Desc: "Deux candidats (losmapimod et AI_PERI_08 inédit) validés en docking 3D, eau explicite 5 ns et Boltz-2 face à SW033291.",
    camp1Link: "Voir les fiches paillasse →",
    camp2Tag: "NLRP3 · INFLAMMAGING",
    camp2Status: "Actif",
    camp2Desc: "Calibré sur MCC950 (+ADP) : CHEMBL125343 valide Boltz-2 (61,7 %) et MD 5 ns (tenue marginale 5,20 Å) ; Vague 2 à 0/8.",
    camp2Link: "Explorer en 3D →",
    camp3Tag: "CD38 · MÉTABOLISME & NAD+",
    camp3Status: "1 finaliste",
    camp3Desc: "La phtalazinone inédite CD38_W3_02 valide Boltz-2 (63,3 %, ~31 nM) et surpasse 78c en eau explicite 5 ns (2,37 Å, fin 1,90 Å, 33 contacts).",
    camp3Link: "Voir la fiche paillasse →",
    lbTitle: "Classement des contributeurs (Live + Vérifiés)",
    lbShow: "Voir le classement ▾",
    lbHide: "Masquer le classement ▴",
    btnAgent: "Copier pour mon IA",
    noteAgent: "Collez dans Claude Code, Antigravity, Codex, Cursor, ChatGPT ou Gemini — votre IA s'occupe de tout.",
    btnWin: "Copier (PowerShell)",
    btnUnix: "Copier (Mac / Linux)",
    notePc: "Auto-détecte CPU/GPU · 50 % en basse priorité · Cibles gérées automatiquement · Ctrl+C pour arrêter.",
    detectedWin: "Windows",
    switchToUnix: "Passer sur Mac/Linux",
    detectedUnix: "Mac / Linux",
    switchToWin: "Passer sur Windows",
    deskOffline: "Desk hors-ligne",
    deskUnavail: "Statut live indisponible",
    zeroActivePill: "Réseau ouvert · Prêt pour un nœud CPU, GPU ou IA",
    zeroActiveSub: "Aucun contributeur connecté ces 20 dernières minutes",
    zeroActiveRow: "Aucun PC ou agent actif pour le moment. Lancez une commande ci-dessus pour apparaître ici.",
    dockedKpi: "Molécules testées",
    pearlsKpi: "Candidats 3D",
    audKpi: "Dossiers IA",
    targetsKpi: "Cibles actives",
    onlineLabel: "En ligne",
    lbLoading: "Chargement des contributeurs…",
    lbEmpty: "En attente de contributeurs",
    lbEmptyRow: "Aucun contributeur enregistré pour l'instant.",
    wetlabLine: "Vous travaillez dans un labo universitaire ou hospitalier ? Proposez votre cible du vieillissement pour un criblage ouvert gratuit.",
    ctaSponsorLab: "Page Pour les labos →"
  }
});

function toggleJoinOs() {
  detectedOs = (detectedOs === "win") ? "unix" : "win";
  renderJoinBox();
}

function toggleJoinOptions() {
  const box = document.getElementById("joinOptions");
  const btn = document.getElementById("advToggleBtn");
  if (!box) return;
  const isOpen = box.classList.toggle("open");
  if (btn) btn.textContent = t(isOpen ? "optToggleOpen" : "optToggle");
}

function toggleLeaderboard() {
  const drawer = document.getElementById("leaderboardDrawer");
  const btn = document.getElementById("lbToggleBtn");
  if (!drawer) return;
  const isOpen = drawer.classList.toggle("open");
  if (btn) btn.textContent = t(isOpen ? "lbHide" : "lbShow");
}

function renderJoinBox() {
  const base = getSiteBase();
  const handle = sanitizeHandle(document.getElementById("joinHandle")?.value || "");
  const osWrap = document.getElementById("osSwitchWrap");
  const pcOpts = document.getElementById("joinPcOpts");
  const lvl = document.getElementById("joinLevelSelect")?.value || "balanced";
  const hw = document.getElementById("joinHwSelect")?.value || "auto";
  const isAi = (activeJoinMode === "agent");
  if (pcOpts) pcOpts.style.display = isAi ? "none" : "inline-flex";

  let cmd = "", btn = "", note = "";
  if (isAi) {
    cmd = handle ? `Read ${base}/join.txt and follow it. Handle: ${handle}` : `Read ${base}/join.txt and follow it.`;
    btn = t("btnAgent");
    note = t("noteAgent");
    if (osWrap) osWrap.innerHTML = "";
  } else {
    if (detectedOs === "win") {
      const psVars = [];
      if (lvl !== "balanced") psVars.push(`$env:OAD_LEVEL="${lvl}"`);
      if (hw === "cpu") psVars.push(`$env:OAD_NO_GPU="1"`);
      if (hw === "gpu") psVars.push(`$env:OAD_MODE="gpu"`);
      if (handle) psVars.push(`$env:OAD_NODE="${handle}"`);
      cmd = psVars.length ? `${psVars.join("; ")}; irm ${base}/join.ps1 | iex` : `irm ${base}/join.ps1 | iex`;
      btn = t("btnWin");
      if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedWin"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToUnix"))}</button>`;
    } else {
      const shVars = [];
      if (lvl !== "balanced") shVars.push(`OAD_LEVEL=${lvl}`);
      if (hw === "cpu") shVars.push(`OAD_NO_GPU=1`);
      if (hw === "gpu") shVars.push(`OAD_MODE=gpu`);
      if (handle) shVars.push(`OAD_NODE="${handle}"`);
      cmd = shVars.length ? `curl -sSL ${base}/join.sh | ${shVars.join(" ")} bash` : `curl -sSL ${base}/join.sh | bash`;
      btn = t("btnUnix");
      if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedUnix"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToWin"))}</button>`;
    }
    note = t("notePc");
  }
  document.getElementById("joinCmd").textContent = cmd;
  document.getElementById("copyBtn").textContent = btn;
  document.getElementById("joinNote").textContent = note;
  document.querySelectorAll(".seg-btn[data-mode]").forEach(el => {
    el.classList.toggle("active", el.getAttribute("data-mode") === activeJoinMode);
  });
}

function setJoinMode(mode) {
  activeJoinMode = (mode === "agent") ? "agent" : "pc";
  renderJoinBox();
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

function toggleLivePanel() {
  document.getElementById("liveNodesPanel").classList.toggle("open");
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
    refreshTargetTotals();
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

function renderSummaryStats() {
  if (!DATA) return;
  const el = document.getElementById("summaryStats");
  if (!el) return;
  const s = DATA.summary;
  const valLabel = (s.targets_validated !== undefined && s.targets_total !== undefined)
    ? `${s.targets_validated} / ${s.targets_total}`
    : String(s.targets_active ?? "-");
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const dockedDisplay = Math.max(s.total_docked || 0, deskDocked);
  const audDisplay = Math.max(s.total_audited ?? 0, deskAudits);
  el.innerHTML = [
    [dockedDisplay.toLocaleString(), t("dockedKpi")],
    [(s.total_pearls || 0).toLocaleString(), t("pearlsKpi")],
    [audDisplay.toLocaleString(), t("audKpi")],
    [valLabel, t("targetsKpi")]
  ].map(([num, lbl]) => `<div><div class="kpi-num">${escHtml(num)}</div><div class="kpi-label">${escHtml(lbl)}</div></div>`).join("");
}

function renderCampaignLines() {
  if (!DATA) return;
  const fr = (activeLang === "fr");
  const targets = DATA.targets || [];
  const pgdh = targets.find(trg => trg.target_id === "15pgdh");
  const nlrp3 = targets.find(trg => trg.target_id === "nlrp3");
  const cd38 = targets.find(trg => trg.target_id === "cd38");

  const elPgdh = document.getElementById("pgdhLiveLine");
  if (elPgdh && pgdh) {
    const pearls = (pgdh.pearls || []).length;
    elPgdh.textContent = fr
      ? `${(pgdh.docked_count || 0).toLocaleString()} dockés · ${pearls} perles · AUROC ${pgdh.auroc ?? "-"}`
      : `${(pgdh.docked_count || 0).toLocaleString()} docked · ${pearls} hits · AUROC ${pgdh.auroc ?? "-"}`;
  }
  const elNlrp3 = document.getElementById("nlrp3LiveLine");
  if (elNlrp3 && nlrp3) {
    const pearls = nlrp3.pearls || [];
    const aud = pearls.filter(p => !!p.audit_verdict).length;
    elNlrp3.textContent = fr
      ? `${(nlrp3.docked_count || 0).toLocaleString()} dockés · ${pearls.length} perles · ${aud} dossiers IA`
      : `${(nlrp3.docked_count || 0).toLocaleString()} docked · ${pearls.length} hits · ${aud} AI dossiers`;
  }
  const elCd38 = document.getElementById("cd38LiveLine");
  if (elCd38 && cd38) {
    const pearls = (cd38.pearls || []).length;
    elCd38.textContent = fr
      ? `AUROC ${cd38.auroc ?? "-"} · ${(cd38.docked_count || 0).toLocaleString()} dockés · ${pearls} perles`
      : `AUROC ${cd38.auroc ?? "-"} · ${(cd38.docked_count || 0).toLocaleString()} docked · ${pearls} hits`;
  }
}

function renderLeaderboard() {
  const tbody = document.getElementById("leaderboardBody");
  const summaryEl = document.getElementById("lbSummary");
  const barEl = document.getElementById("lbBarSummary");
  if (!tbody) return;
  const merged = new Map();
  if (DATA && Array.isArray(DATA.contributors)) {
    for (const c of DATA.contributors) {
      const vsubs = c.verified_submissions || 0;
      merged.set(c.node_name, {
        node_name: c.node_name, mode: "cpu", os: "", cores: 0, docked_count: 0,
        verified_subs: vsubs, pearls_desk: 0, gpu_md_count: 0, audits_count: 0,
        points: vsubs * 10, active: false, last_seen_at: ""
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
        node_name: row.node_name, mode: row.mode || "cpu", os: row.os || "", cores: row.cores || 0,
        docked_count: dockCnt, verified_subs: prev.verified_subs || 0, pearls_desk: pearlCnt,
        gpu_md_count: gpuCnt, audits_count: audCnt, points: Math.max(pts, prev.points || 0),
        active: !!row.active, last_seen_at: row.last_seen_at || ""
      });
    }
  }
  const items = Array.from(merged.values()).sort((a, b) => {
    if (a.active !== b.active) return a.active ? -1 : 1;
    if ((b.points || 0) !== (a.points || 0)) return (b.points || 0) - (a.points || 0);
    return (b.docked_count || 0) - (a.docked_count || 0);
  });
  if (items.length === 0) {
    if (summaryEl) summaryEl.textContent = t("lbEmpty");
    if (barEl) barEl.textContent = t("lbEmpty");
    tbody.innerHTML = `<tr><td colspan="7" style="color:var(--muted)">${escHtml(t("lbEmptyRow"))}</td></tr>`;
    return;
  }
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const fr = (activeLang === "fr");
  const topNames = items.slice(0, 3).map(c => c.node_name).join(", ");
  if (barEl) {
    barEl.innerHTML = fr
      ? `Propulsé par <strong>${items.length} contributeur(s)</strong> · Top : ${escHtml(topNames)}`
      : `Powered by <strong>${items.length} contributor(s)</strong> · Top: ${escHtml(topNames)}`;
  }
  if (summaryEl) {
    summaryEl.textContent = fr
      ? `${items.length} contributeur(s) · ${deskDocked.toLocaleString()} dockings · ${deskGpu} GPU MD · ${deskAudits} audits IA`
      : `${items.length} contributor(s) · ${deskDocked.toLocaleString()} dockings · ${deskGpu} GPU MD · ${deskAudits} AI audits`;
  }
  tbody.innerHTML = items.slice(0, 10).map((c, idx) => {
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

function onLangChanged() {
  renderJoinBox();
  const box = document.getElementById("joinOptions");
  const advBtn = document.getElementById("advToggleBtn");
  if (advBtn) advBtn.textContent = t(box && box.classList.contains("open") ? "optToggleOpen" : "optToggle");
  const drawer = document.getElementById("leaderboardDrawer");
  const lbBtn = document.getElementById("lbToggleBtn");
  if (lbBtn) lbBtn.textContent = t(drawer && drawer.classList.contains("open") ? "lbHide" : "lbShow");
  if (DATA) {
    renderSummaryStats();
    renderCampaignLines();
    renderLeaderboard();
  }
  if (lastLiveStatus) renderLivePanel(lastLiveStatus);
}

function init() {
  applyStaticI18n();
  setJoinMode("pc");
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
  if (!DATA) return;
  renderSummaryStats();
  renderCampaignLines();
  renderLeaderboard();
}

window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def _build_observatory_html() -> str:
    head = _render_head(
        "3D Observatory & 6 Aging Targets — OpenAgingLab",
        "Inspect every crystal pocket, verified 3D ligand pose, 310 K GPU MD score, and AI audit dossier across all 6 aging targets.",
        "https://openaginglab.org/observatory.html",
        og_type="website",
        need_3dmol=True,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("observatory") + r"""
  <main class="wrap">
    <section class="page-head">
      <div>
        <div class="hero-eyebrow" data-i18n="obsEyebrow">3D OBSERVATORY · 6 AGING TARGETS</div>
        <h1 data-i18n-html="obsPageTitle">Explore every target and <em>molecule in 3D</em></h1>
        <p class="page-lead" data-i18n-html="obsPageLead">Switch targets below to inspect benchmark metrics, filter by GPU MD or AI audit status, and rotate each candidate inside its crystal pocket. <a href="method.html" style="color:var(--accent-dark);font-weight:600">Why 3 / 6 targets stay blocked →</a></p>
      </div>
      <div class="sub-mini" id="updatedAt"></div>
    </section>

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

""" + _render_footer() + r"""
  </main>

""" + _render_dossier_modal() + r"""

<script>
""" + _COMMON_JS + r"""
let activeTargetIdx = 0;
let activeFilter = "all";
let currentPage = 1;
let pageSize = 15;
let selectedPoseId = "";
let viewer = null;

const I18N = mergeI18n({
  en: {
    obsEyebrow: "3D OBSERVATORY · 6 AGING TARGETS",
    obsPageTitle: "Explore every target and <em>molecule in 3D</em>",
    obsPageLead: "Switch targets below to inspect benchmark metrics, filter by GPU MD or AI audit status, and rotate each candidate inside its crystal pocket. <a href=\"method.html\" style=\"color:var(--accent-dark);font-weight:600\">Why 3 / 6 targets stay blocked →</a>",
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
    noPoseTarget: "No 3D pose available for this target yet."
  },
  fr: {
    obsEyebrow: "OBSERVATOIRE 3D · 6 CIBLES DU VIEILLISSEMENT",
    obsPageTitle: "Explorez chaque cible et <em>molécule en 3D</em>",
    obsPageLead: "Sélectionnez une cible pour consulter son benchmark, filtrer par validation GPU MD ou audit IA, et inspecter chaque ligand dans sa poche cristalline. <a href=\"method.html\" style=\"color:var(--accent-dark);font-weight:600\">Pourquoi 3 / 6 cibles restent bloquées →</a>",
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
    noPoseTarget: "Aucune pose 3D disponible pour cette cible pour le moment."
  }
});

function renderTabs() {
  const el = document.getElementById("targetTabs");
  el.innerHTML = DATA.targets.map((trg, i) => {
    const pil = trg.pillar ? `<span class="pillar-tag">[${escHtml(trg.pillar)}]</span>` : "";
    return `<button class="tab ${i===activeTargetIdx?'active':''}" onclick="selectTarget(${i})">${pil}${escHtml(trg.gene)} (${escHtml(trg.target_id)}) — ${(trg.docked_count || 0).toLocaleString()} ${escHtml(t("dockedTabUnit"))}</button>`;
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

function getSortedRows(trg) {
  const merged = [...trg.pearls, ...trg.top_hits.filter(h => !trg.pearls.some(p => p.id === h.id))];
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
    showPose(trg.target_id, targetPose.id, false);
  } else {
    renderReceptorOnly(trg);
  }
}

function ensureViewer() {
  const el = document.getElementById("viewer3d");
  if (!viewer) {
    viewer = $3Dmol.createViewer(el, { backgroundColor: "#F3F7F6" });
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

function renderReceptorOnly(trg) {
  ensureViewer();
  viewer.clear();
  const rec = DATA.receptors[trg.target_id];
  if (rec) {
    viewer.addModel(rec, "pdb");
    viewer.setStyle({}, { cartoon: { color: "spectrum", opacity: 0.85 } });
    viewer.zoomTo({ within: { distance: 12, sel: { x: trg.box.center_x, y: trg.box.center_y, z: trg.box.center_z } } });
    viewer.render();
  }
  document.getElementById("poseMeta").textContent = t("noPoseTarget");
}

function showPose(tid, poseId, fromUser = false) {
  const trg = DATA.targets[activeTargetIdx];
  const allRows = getSortedRows(trg);
  const row = allRows.find(r => r.id === poseId);
  const pose = DATA.poses[poseId];
  if (!row || !pose) return;
  const parsed = pdbqtToCleanPdb(pose);
  if (parsed.count === 0) return;
  let rec = DATA.receptors[tid];
  let confLabel = "";
  const confs = Array.isArray(trg.conformations) ? trg.conformations : [];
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
      if (d2 < bestDist) { bestDist = d2; bestCid = c.pdb_id || ""; }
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
  viewer.setStyle({ model: mRec }, { cartoon: { color: "#5F7D8A", opacity: 0.72 } });
  const mLig = viewer.addModel(parsed.pdb, "pdb");
  viewer.setStyle({ model: mRec, within: { distance: 4.5, sel: { model: mLig } } }, { cartoon: { color: "#475569", opacity: 0.78 }, stick: { colorscheme: "Jmol", radius: 0.12 } });
  viewer.setStyle({ model: mRec, resn: ["NAD", "ADP", "ZN", "NA7", "HSX"] }, { stick: { colorscheme: "orangeCarbon", radius: 0.17 } });
  viewer.setStyle({ model: mLig }, { stick: { color: "#059669", radius: 0.25 }, sphere: { color: "#059669", scale: 0.30 } });
  viewer.zoomTo({ model: mLig }, 450);
  viewer.zoom(0.85, 450);
  viewer.render();

  const fr = (activeLang === "fr");
  const scoreVal = Number(row.consensus_kcal ?? row.score_kcal ?? 0);
  const bindTxt = scoreVal <= -10.5
    ? (fr ? "Très forte" : "Very strong")
    : (scoreVal <= -9.5 ? (fr ? "Forte" : "Strong") : (fr ? "Bonne" : "Good"));
  const tanim = row.max_tanimoto;
  const novTxt = (tanim === null || tanim === undefined || tanim === "")
    ? "-"
    : (Number(tanim) < 0.20 ? (fr ? "Très inédite" : "Highly novel") : (Number(tanim) < 0.35 ? (fr ? "Structure nouvelle" : "Novel scaffold") : (fr ? "Proche d'actifs" : "Known-like")));

  let mdCardCls = "";
  let mdValTxt = fr ? "Non testée" : "Not tested yet";
  let mdSubTxt = "—";
  if (row.md_verdict) {
    const v = String(row.md_verdict);
    if (v.startsWith("STABLE")) {
      mdCardCls = "ok";
      mdValTxt = fr ? "Stable dans la poche" : "Stable in pocket";
    } else if (v.startsWith("MARGINAL")) {
      mdCardCls = "warn";
      mdValTxt = fr ? "Tenue moyenne" : "Moderate hold";
    } else {
      mdCardCls = "bad";
      mdValTxt = fr ? "Instable" : "Unstable";
    }
    mdSubTxt = `RMSD ${row.md_rmsd_mean_A ?? '-'} Å · ${row.md_persistence_pct ?? '-'}%`;
  }

  let auditBlock = "";
  if (row.audit_verdict) {
    const av = String(row.audit_verdict);
    const avLabel = av === "PROMISING_NOVEL"
      ? (fr ? "Prometteur" : "Promising")
      : (av === "REJECTED_CLINICAL_SAFETY" ? (fr ? "Rejet sécurité" : "Safety flag") : (fr ? "À approfondir" : "Needs data"));
    auditBlock = `<div class="pose-audit-box"><strong>${fr ? "Avis IA" : "AI Verdict"} · ${escHtml(avLabel)} :</strong> ${escHtml(row.audit_reason || '')}</div>`;
  }

  const LAB_READY_OBS = {
    "15pgdh_BROAD_02565": {
      enStatus: "In stock (MedChemExpress, Ambeed, LGC)",
      frStatus: "En stock (MedChemExpress, Ambeed, LGC)",
      enAssay: "15-PGDH recombinant assay (PGE2 + NAD+ -> NADH fluo) vs SW033291 (IC50 1.5 nM); check p38 MAPK selectivity.",
      frAssay: "Essai 15-PGDH recombinante (PGE2 + NAD+ -> fluo NADH) face à SW033291 (IC50 1,5 nM) ; vérifier la sélectivité p38 MAPK.",
      pubchem: "https://pubchem.ncbi.nlm.nih.gov/compound/11552706#section=Chemical-Vendors"
    },
    "15pgdh_AI_PERI_08": {
      enStatus: "Custom synthesis (AI de novo · CID 0)",
      frStatus: "Synthèse à façon (IA de novo · inédit PubChem)",
      enAssay: "15-PGDH recombinant assay (PGE2 + NAD+ -> NADH fluo) vs SW033291; verify aqueous solubility at pH 7.4.",
      frAssay: "Essai 15-PGDH recombinante (PGE2 + NAD+ -> fluo NADH) face à SW033291 ; vérifier solubilité à pH 7,4.",
      pubchem: ""
    },
    "nlrp3_CHEMBL125343": {
      enStatus: "Custom synthesis / ChEMBL catalog (CID 44351048)",
      frStatus: "Synthèse à façon / ChEMBL (CID 44351048)",
      enAssay: "THP-1 or BMDM macrophages (LPS + nigericin -> IL-1β ELISA) vs MCC950 (~7.5 nM); note marginal 5 ns MD tail drift (5.20 Å).",
      frAssay: "Macrophages THP-1 ou BMDM (LPS + nigéricine -> ELISA IL-1β) face à MCC950 (~7,5 nM) ; noter la dérive MD 5 ns (5,20 Å).",
      pubchem: "https://pubchem.ncbi.nlm.nih.gov/compound/44351048"
    }
  };
  let labReadyBlock = "";
  const lr = LAB_READY_OBS[poseId];
  if (lr) {
    const lrStatus = fr ? lr.frStatus : lr.enStatus;
    const lrAssay = fr ? lr.frAssay : lr.enAssay;
    const pcLink = lr.pubchem
      ? `<a href="${escHtml(lr.pubchem)}" target="_blank" rel="noopener noreferrer">${fr ? "Fiche PubChem ↗" : "PubChem Vendors ↗"}</a>`
      : "";
    labReadyBlock = `<div class="pose-lab-box">
      <div class="pose-lab-head">
        <strong>🧪 ${fr ? "Prêt-à-la-paillasse" : "Wet-Lab Ready"}</strong>
        <span class="badge">${escHtml(lrStatus)}</span>
      </div>
      <div>${escHtml(lrAssay)}</div>
      <div class="pose-lab-links">
        <a href="results.html#lab-ready">${fr ? "Dossier complet &amp; benchmarks négatifs →" : "Full pack &amp; negative benchmarks →"}</a>
        ${pcLink}
      </div>
    </div>`;
  }

  const confSpan = confLabel ? ` | Conformation : <code>${escHtml(confLabel)}</code>` : "";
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
  const legendHtml = fr
    ? `<span class="leg-item"><span class="leg-dot" style="background:#059669"></span>Vert : molécule candidate</span><span class="leg-item"><span class="leg-dot" style="background:#EA580C"></span>Orange : cofacteur naturel</span><span class="leg-item"><span class="leg-dot" style="background:#64748B"></span>Gris : enzyme cible</span>`
    : `<span class="leg-item"><span class="leg-dot" style="background:#059669"></span>Green: candidate molecule</span><span class="leg-item"><span class="leg-dot" style="background:#EA580C"></span>Orange: natural cofactor</span><span class="leg-item"><span class="leg-dot" style="background:#64748B"></span>Gray: target enzyme</span>`;

  document.getElementById("poseMeta").innerHTML = `
    <div class="pose-legend">${legendHtml}</div>
    <div class="pose-title-row">
      <strong>${escHtml(row.name)}</strong>
      <span class="badge">${escHtml(row.phase || '-')}</span>
    </div>
    <div class="pose-cards">
      <div class="pose-card ok">
        <div class="pose-card-k">${fr ? "Accroche 3D" : "3D Binding"}</div>
        <div class="pose-card-v">${escHtml(bindTxt)}</div>
        <div class="pose-card-sub">${row.consensus_kcal ?? row.score_kcal} kcal/mol</div>
      </div>
      <div class="pose-card">
        <div class="pose-card-k">${fr ? "Originalité" : "Novelty"}</div>
        <div class="pose-card-v">${escHtml(novTxt)}</div>
        <div class="pose-card-sub">Tanimoto ${tanim ?? '-'}</div>
      </div>
      <div class="pose-card ${mdCardCls}">
        <div class="pose-card-k">${fr ? "Tenue à 37 °C" : "37 °C Stability"}</div>
        <div class="pose-card-v">${escHtml(mdValTxt)}</div>
        <div class="pose-card-sub">${escHtml(mdSubTxt)}</div>
      </div>
    </div>
    ${auditBlock}
    ${labReadyBlock}
    <div class="pose-actions">
      <button type="button" class="btn-mini" id="sharePoseBtn" onclick="sharePoseLink('${escHtml(tid)}','${escHtml(poseId)}')">${escHtml(t("btnSharePose"))}</button>
      ${dossierBtn}
    </div>
    <details class="pose-details">
      <summary>${fr ? "Détails techniques &amp; SMILES" : "Technical details &amp; SMILES"}</summary>
      <div class="pose-tech">
        Contacts : <code>${row.contacts || '-'}</code> (${fr ? 'polaires' : 'polar'} : <code>${row.polar || '-'}</code>)${confSpan}<br>
        ${fr ? 'Résidus' : 'Residues'} : <code>${escHtml(row.residues || '-')}</code>
        ${mdLine}<br>
        SMILES : <code>${escHtml(row.smiles)}</code>
      </div>
    </details>
  `;
  if (fromUser && window.innerWidth <= 1000) {
    document.getElementById("viewerPanel")?.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function sharePoseLink(tid, poseId) {
  const url = `${getSiteBase()}/observatory.html?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`;
  try {
    if (window.location.protocol === "http:" || window.location.protocol === "https:") {
      window.history.replaceState(null, "", `observatory.html?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`);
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

function onLangChanged() {
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderTabs();
  const curTarget = DATA.targets[activeTargetIdx];
  if (curTarget) {
    updateTargetHeader(curTarget);
    renderTable();
    if (selectedPoseId && DATA.poses[selectedPoseId]) {
      showPose(curTarget.target_id, selectedPoseId, false);
    }
  }
}

function init() {
  applyStaticI18n();
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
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
  refreshTargetTotals();
}

let _resizeTimer = null;
window.addEventListener("resize", () => {
  clearTimeout(_resizeTimer);
  _resizeTimer = setTimeout(() => { if (viewer) { viewer.resize(); viewer.render(); } }, 150);
});
window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def _build_results_html() -> str:
    head = _render_head(
        "Pre-Lab Results & Verification Reports — OpenAgingLab",
        "15-PGDH pre-lab finalists (losmapimod & AI_PERI_08 vs SW033291), Boltz-2 neural co-folding, 5 ns explicit-water MD, and full open-science reports.",
        "https://openaginglab.org/results.html",
        og_type="article",
        need_3dmol=False,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("results") + r"""
  <main class="wrap">
    <section class="page-head">
      <div>
        <div class="hero-eyebrow" data-i18n="resEyebrow">PRE-LAB RESEARCH · OPEN DATA</div>
        <h1 data-i18n-html="resPageTitle">Pre-Lab Finalists &amp; <em>Verification Reports</em></h1>
        <p class="page-lead" data-i18n="resPageLead">All computational checkpoints, divergent cases, and raw simulation trajectories are published openly before the first wet-lab enzyme assay.</p>
      </div>
      <div class="sub-mini" id="updatedAt"></div>
    </section>

    <section class="finalists-panel" id="finalistsSection">
      <div class="live-panel-head" style="margin-bottom:4px">
        <h2 class="sec-title" data-i18n="finTitle">Campaign #1 · 15-PGDH Finalists (Muscle Regeneration)</h2>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3BC_boltz2_explicit5ns.md" target="_blank" rel="noopener noreferrer" data-i18n="finReport3bc">📄 Level-3B/3C Report</a>
          <a class="btn-mini" href="https://colab.research.google.com/github/MrZaow/open-aging-dock/blob/main/notebooks/boltz2_level3b_15pgdh.ipynb" target="_blank" rel="noopener noreferrer" data-i18n="finColab">🧪 Boltz-2 Colab (Level 3B)</a>
          <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md" target="_blank" rel="noopener noreferrer" data-i18n="finReport">📊 Level-3A Report</a>
        </div>
      </div>
      <div class="sub" style="margin-top:0" data-i18n="finSub">Two top candidates survived all 3 independent virtual checks (3D docking, 5 ns water MD, and Boltz-2 co-folding) head-to-head against the real drug SW033291.</div>
      <div class="benchmark-strip" id="finBenchmarkStrip" data-i18n-html="finBenchBar">
        <span><strong>Positive Control Benchmark · SW033291</strong> (real IC50 = 1.5 nM, <em>Science</em> 2021):</span>
        <span><code>Boltz-2: 93.6% (ipTM 0.989)</code> · <code>5 ns Explicit Water: 2.31 Å (100% contacts)</code></span>
      </div>
      <div class="finalists-grid" id="finalistsGrid"></div>
    </section>

    <section class="panel" id="lab-ready">
      <div class="live-panel-head" style="margin-bottom:4px">
        <h2 class="sec-title" data-i18n="labReadyTitle">🧪 Wet-Lab Ready Packs · Top 3 Verified Leads</h2>
      </div>
      <p class="sub" style="margin:0" data-i18n="labReadySub">OpenAgingLab runs computational triage only — everything below is pre-packaged (commercial sourcing, assay protocol, positive control, and honest negative benchmarks) so academic or clinical research teams can plug directly into an existing assay.</p>
      <div class="lab-grid" id="labReadyGrid"></div>
      <div class="lab-neg-box" id="labNegBox"></div>
    </section>

    <section class="panel" id="benchmarks">
      <div class="live-panel-head" style="margin-bottom:4px">
        <h2 class="sec-title" style="font-size:22px" data-i18n="benchTitle">🧭 6-Target AI &amp; 3D Benchmark Matrix (Reproducible Setups)</h2>
        <a class="btn-mini" href="wetlab.html" data-i18n="benchProposeBtn">+ Propose a target →</a>
      </div>
      <p class="sub" style="margin:0" data-i18n="benchSub">Exact crystal conformations, mandatory cofactors, Vina AUROC gating, and Boltz-2 positive-control calibrations across all 6 aging targets.</p>
      <div class="bench-table-wrap" id="benchmarksWrap"></div>
    </section>

    <section class="panel">
      <div class="live-panel-head" style="margin-bottom:4px">
        <h2 class="sec-title" style="font-size:22px" data-i18n="repTitle">Published Scientific Reports &amp; Raw Archives</h2>
      </div>
      <p class="sub" style="margin:0" data-i18n="repSub">Every number on this page is backed by raw logs, PDBQT poses, and JSON trajectories committed on GitHub.</p>
      <div class="reports-grid">
        <a class="report-link-card" href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3BC_boltz2_explicit5ns.md" target="_blank" rel="noopener noreferrer">
          <strong data-i18n="rep1Title">📄 Level-3B &amp; 3C Verification Report</strong>
          <span data-i18n="rep1Desc">Boltz-2 neural co-folding + 5 ns TIP3P explicit-water MD across all 5 candidates vs SW033291, including pocket distances and filgotinib / AI_PERI_07 honesty notes.</span>
        </a>
        <a class="report-link-card" href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md" target="_blank" rel="noopener noreferrer">
          <strong data-i18n="rep2Title">📊 Level-3A Pre-Wet-Lab Report</strong>
          <span data-i18n="rep2Desc">Physiological pH 7.4 re-docking, 6-target off-target selectivity panel, ESOL solubility, BBB permeability, hERG risk, and ChEMBL ≥70% pharmacology cousins.</span>
        </a>
        <a class="report-link-card" href="https://github.com/MrZaow/open-aging-dock/tree/main/results" target="_blank" rel="noopener noreferrer">
          <strong data-i18n="rep3Title">🗂️ Raw Boltz-2 &amp; 5 ns MD JSON Archives</strong>
          <span data-i18n="rep3Desc">Download boltz2_level3b_results.json, md_explicit_5ns_SW033291.json, and md_explicit_5ns_AI_PERI_08_COO.json directly from the repository.</span>
        </a>
      </div>
    </section>

    <section class="panel" id="nlrp3CardSection">
      <div class="live-panel-head" style="margin-bottom:6px">
        <h2 class="sec-title" style="font-size:22px" data-i18n="camp2Heading">Active Campaign #2 · NLRP3 Inflammasome</h2>
        <a class="btn-secondary" href="observatory.html?target=nlrp3" data-i18n="camp2Btn">Explore NLRP3 in 3D →</a>
      </div>
      <p class="sub" style="margin:0 0 12px" data-i18n="camp2Desc">Chronic IL-1β/IL-18 inflammasome screening (conformations 7ALV &amp; 7PZC). Next steps: calibrate against clinical reference MCC950, audit fresh ChEMBL hits, and sweep the Broad Repurposing Hub.</p>
      <div class="camp-meta" id="nlrp3LiveMeta"></div>
    </section>

    <div class="cta-box">
      <div>
        <strong style="font-size:16px" data-i18n="ctaResTitle">Working in an academic, clinical, or pharma research lab on aging?</strong>
        <div class="sub" style="margin-top:4px" data-i18n="ctaResSub">Already running one of these assays or studying another aging protein? We run open 3D virtual screening, Boltz-2 co-folding, and MD triage at zero cost.</div>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <a class="btn-primary" href="wetlab.html" data-i18n="ctaWetlabBtn">Propose a target / For Labs →</a>
        <a class="btn-secondary" href="method.html" data-i18n="ctaMethodBtn">Read Methodology</a>
      </div>
    </div>

""" + _render_footer() + r"""
  </main>

""" + _render_dossier_modal() + r"""

<script>
""" + _COMMON_JS + r"""
const I18N = mergeI18n({
  en: {
    resEyebrow: "PRE-LAB RESEARCH · OPEN DATA",
    resPageTitle: "Pre-Lab Finalists &amp; <em>Verification Reports</em>",
    resPageLead: "All computational checkpoints, divergent cases, and raw simulation trajectories are published openly before the first wet-lab enzyme assay.",
    finTitle: "Campaign #1 · 15-PGDH Finalists (Muscle Regeneration)",
    finReport3bc: "📄 Level-3B/3C Report",
    finColab: "🧪 Boltz-2 Colab (Level 3B)",
    finReport: "📊 Level-3A Report",
    finSub: "Two top candidates survived all 3 independent virtual checks (3D docking, 5 ns water MD, and Boltz-2 co-folding) head-to-head against the real drug SW033291.",
    finBenchBar: "<span><strong>Positive Control Benchmark · SW033291</strong> (real IC50 = 1.5 nM, <em>Science</em> 2021):</span><span><code>Boltz-2: 93.6% (ipTM 0.989)</code> · <code>5 ns Explicit Water: 2.31 Å (100% contacts)</code></span>",
    btn3d: "👁️ 3D View",
    finStepsDone: "✅ CPU · ✅ 5 ns MD · ✅ Boltz-2 · ⏳ Wet-Lab",
    finCards: {
      "15pgdh_AI_PERI_08": { role: "AI De Novo · #1 Novel", cls: "ai", desc: "Alkyne-free non-BBB design (-COO⁻ at pH 7.4). Novel InChIKey (0 hits in PubChem/ChEMBL). Tighter than SW033291 in 5 ns explicit water (2.22 Å, 52.5 contacts).", boltz: "Boltz-2: 81.3% (ipTM 0.981)", md5ns: "5 ns MD: 2.22 Å (100%)", mdClass: "ok" },
      "15pgdh_BROAD_02565": { role: "Phase 3 · #1 Repurposing", cls: "drug", desc: "Losmapimod (clinical p38 MAPK). Clean clinical safety, low hERG, passed BOTH Boltz-2 co-folding (86.6%, #1 finalist) and 5 ns explicit water MD (2.51 Å).", boltz: "Boltz-2: 86.6% (ipTM 0.970)", md5ns: "5 ns MD: 2.51 Å (100%)", mdClass: "ok" },
      "15pgdh_AI_PERI_07": { role: "AI De Novo · Superseded", cls: "ai", desc: "Neutral N-acylated amide (-CONH₂, QED 0.74). Intermediate in Boltz-2 (51.5%) and drifted to 4.40 Å at 1 ns in explicit water (stopped; superseded by AI_PERI_08_COO).", boltz: "Boltz-2: 51.5% (ipTM 0.970)", md5ns: "1 ns MD: 4.40 Å drift (stopped)", mdClass: "warn" },
      "15pgdh_BROAD_01797": { role: "Approved Drug", cls: "drug", desc: "Filgotinib (JAK1, Phase 4). Very tight in pure 5 ns water MD (1.50 Å, 100% contacts), but downgraded by Boltz-2 affinity (31.1% p_bind) — kept transparently as a divergent case.", boltz: "Boltz-2: 31.1% (flagged)", boltzWarn: true, md5ns: "5 ns MD: 1.50 Å (100%)", mdClass: "ok" }
    },
    repTitle: "Published Scientific Reports & Raw Archives",
    repSub: "Every number on this page is backed by raw logs, PDBQT poses, and JSON trajectories committed on GitHub.",
    rep1Title: "📄 Level-3B & 3C Verification Report",
    rep1Desc: "Boltz-2 neural co-folding + 5 ns TIP3P explicit-water MD across all 5 candidates vs SW033291, including pocket distances and filgotinib / AI_PERI_07 honesty notes.",
    rep2Title: "📊 Level-3A Pre-Wet-Lab Report",
    rep2Desc: "Physiological pH 7.4 re-docking, 6-target off-target selectivity panel, ESOL solubility, BBB permeability, hERG risk, and ChEMBL ≥70% pharmacology cousins.",
    rep3Title: "🗂️ Raw Boltz-2 & 5 ns MD JSON Archives",
    rep3Desc: "Download boltz2_level3b_results.json, md_explicit_5ns_cd38_W3_02.json, md_explicit_5ns_cd38_78c.json, and md_explicit_5ns_AI_PERI_08_COO.json directly from the repository.",
    camp2Heading: "Active Campaign #2 · NLRP3 Inflammasome",
    camp2Btn: "Explore NLRP3 in 3D →",
    camp2Desc: "Chronic IL-1β/IL-18 inflammasome screening (7ALV & 7PZC + ADP). Calibrated on MCC950 (69.0% p_bind); CHEMBL125343 cleared Boltz-2 (61.7%) and 5 ns MD (marginal tail 5.20 Å), while Wave 2 passed 0/8.",
    labReadyTitle: "🧪 Wet-Lab Ready Packs · Top 4 Verified Leads",
    labReadySub: "OpenAgingLab runs computational triage only — everything below is pre-packaged (commercial sourcing, assay protocol, positive control, and honest negative benchmarks) so academic or clinical research teams can plug directly into an existing assay.",
    benchTitle: "🧭 6-Target AI & 3D Benchmark Matrix (Reproducible Setups)",
    benchProposeBtn: "+ Propose a target →",
    benchSub: "Exact crystal conformations, mandatory cofactors, Vina AUROC gating, and Boltz-2 positive-control calibrations across all 6 aging targets.",
    ctaResTitle: "Working in an academic, clinical, or pharma research lab on aging?",
    ctaResSub: "Already running one of these assays or studying another aging protein? We run open 3D virtual screening, Boltz-2 co-folding, and MD triage at zero cost.",
    ctaWetlabBtn: "Propose a target / For Labs →",
    ctaMethodBtn: "Read Methodology"
  },
  fr: {
    resEyebrow: "RECHERCHE PRÉ-LABO · DONNÉES OUVERTES",
    resPageTitle: "Finalistes Pré-Labo &amp; <em>Rapports de Vérification</em>",
    resPageLead: "Tous les points de contrôle, cas divergents et trajectoires brutes sont publiés ouvertement avant le premier test enzymatique en laboratoire.",
    finTitle: "Campagne n°1 · Finalistes 15-PGDH (Régénération musculaire)",
    finReport3bc: "📄 Rapport 3B+3C",
    finColab: "🧪 Boltz-2 Colab (Niveau 3B)",
    finReport: "📊 Rapport Niveau 3A",
    finSub: "Deux candidats ont franchi les 3 filtres virtuels indépendants (docking 3D, dynamique en eau 5 ns et co-folding Boltz-2) face au vrai médicament étalon SW033291.",
    finBenchBar: "<span><strong>Étalon Positif · SW033291</strong> (IC50 réel = 1,5 nM, <em>Science</em> 2021) :</span><span><code>Boltz-2 : 93,6 % (ipTM 0,989)</code> · <code>Eau explicite 5 ns : 2,31 Å (100 % contacts)</code></span>",
    btn3d: "👁️ Vue 3D",
    finStepsDone: "✅ CPU · ✅ MD 5 ns · ✅ Boltz-2 · ⏳ Labo",
    finCards: {
      "15pgdh_AI_PERI_08": { role: "AI De Novo · N°1 Inédit", cls: "ai", desc: "Design sans alcyne ni passage cerveau (-COO⁻ à pH 7,4). InChIKey inédit (absent de PubChem/ChEMBL). Fait jeu égal et dépasse SW033291 sur 5 ns en eau explicite (2,22 Å, 52,5 contacts).", boltz: "Boltz-2 : 81,3 % (ipTM 0,981)", md5ns: "MD 5 ns : 2,22 Å (100 %)", mdClass: "ok" },
      "15pgdh_BROAD_02565": { role: "Phase 3 · N°1 Repositionnement", cls: "drug", desc: "Losmapimod (p38 MAPK clinique). Profil sécurité solide, hERG faible, valide à la fois Boltz-2 (86,6 %, n°1 finaliste) et 5 ns d'eau explicite (2,51 Å, 100 % contacts).", boltz: "Boltz-2 : 86,6 % (ipTM 0,970)", md5ns: "MD 5 ns : 2,51 Å (100 %)", mdClass: "ok" },
      "15pgdh_AI_PERI_07": { role: "AI De Novo · Surclassé", cls: "ai", desc: "Amide N-acylé neutre (-CONH₂, QED 0,74). Score intermédiaire sous Boltz-2 (51,5 %) et dérive à 4,40 Å dès 1 ns en eau explicite (interrompu ; surclassé par AI_PERI_08_COO).", boltz: "Boltz-2 : 51,5 % (ipTM 0,970)", md5ns: "MD 1 ns : dérive 4,40 Å (stoppé)", mdClass: "warn" },
      "15pgdh_BROAD_01797": { role: "Médicament", cls: "drug", desc: "Filgotinib (JAK1, Phase 4). Très stable en physique pure sur 5 ns (1,50 Å, 100 % contacts), mais déclassé par l'affinité Boltz-2 (31,1 % p_bind) — conservé en toute transparence comme cas divergent.", boltz: "Boltz-2 : 31,1 % (signalé)", boltzWarn: true, md5ns: "MD 5 ns : 1,50 Å (100 %)", mdClass: "ok" }
    },
    repTitle: "Rapports scientifiques publiés & archives brutes",
    repSub: "Chaque métrique affichée ici est adossée aux journaux bruts, poses PDBQT et trajectoires JSON archivés sur GitHub.",
    rep1Title: "📄 Rapport complet Niveau 3B & 3C",
    rep1Desc: "Co-folding Boltz-2 + dynamique 5 ns en eau explicite TIP3P sur les 5 candidats face à SW033291, avec distances catalytiques et analyse honnête de filgotinib / AI_PERI_07.",
    rep2Title: "📊 Rapport Niveau 3A Pré-Wet-Lab",
    rep2Desc: "Re-docking à pH 7,4 physiologique, panel hors-cible 6 protéines, solubilité ESOL, passage BHE, risque hERG et cousins ChEMBL ≥70 %.",
    rep3Title: "🗂️ Archives JSON brutes Boltz-2 & MD 5 ns",
    rep3Desc: "Télécharger boltz2_level3b_results.json, md_explicit_5ns_cd38_W3_02.json, md_explicit_5ns_cd38_78c.json et md_explicit_5ns_AI_PERI_08_COO.json directement depuis le dépôt.",
    camp2Heading: "Campagne active n°2 · Inflammasome NLRP3",
    camp2Btn: "Explorer NLRP3 en 3D →",
    camp2Desc: "Criblage de l'inflammasome IL-1β/IL-18 (7ALV & 7PZC + ADP). Calibré sur MCC950 (69,0 % p_bind) ; CHEMBL125343 valide Boltz-2 (61,7 %) et 5 ns MD (tenue marginale 5,20 Å), alors que la Vague 2 passe à 0/8.",
    labReadyTitle: "🧪 Dossiers Prêt-à-la-paillasse · Top 4 candidats vérifiés",
    labReadySub: "OpenAgingLab ne réalise pas de tests en laboratoire en interne : tout est préparé ci-dessous (disponibilité commerciale, protocole de dosage, contrôle positif et benchmarks négatifs assumés) pour une équipe de recherche qui dispose déjà de l'essai.",
    benchTitle: "🧭 Matrice des 6 cibles : Benchmarks IA & 3D (Setups reproductibles)",
    benchProposeBtn: "+ Proposer une cible →",
    benchSub: "Conformations cristallines, cofacteurs obligatoires, seuils AUROC Vina et calibrations Boltz-2 sur nos 6 cibles du vieillissement.",
    ctaResTitle: "Vous travaillez dans un laboratoire universitaire, hospitalier ou R&D sur le vieillissement ?",
    ctaResSub: "Vous avez déjà l'un de ces tests à la paillasse ou une autre protéine d'intérêt ? Nous pouvons exécuter gratuitement le criblage 3D, Boltz-2 et le tri MD.",
    ctaWetlabBtn: "Proposer une cible / Pour les labos →",
    ctaMethodBtn: "Lire la Méthode"
  }
});

function renderFinalists() {
  const grid = document.getElementById("finalistsGrid");
  if (!grid || !DATA) return;
  const cardsMeta = (I18N[activeLang] || I18N.en).finCards;
  const order = ["15pgdh_AI_PERI_08", "15pgdh_BROAD_02565", "15pgdh_AI_PERI_07", "15pgdh_BROAD_01797"];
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
    const mdTxt = meta.md5ns || (r.md_verdict
      ? `MD ${r.md_replicates > 1 ? r.md_replicates + '×100ps' : '50ps'}: ${r.md_rmsd_mean_A} Å`
      : "MD: -");
    const hasDossier = !!(DATA.dossiers && DATA.dossiers[id]);
    cards.push(`<div class="fin-card">
      <div class="fin-top">
        <div class="fin-title">${escHtml(r.name)}</div>
        <span class="fin-role ${escHtml(meta.cls)}">${escHtml(meta.role)}</span>
      </div>
      <div class="fin-desc">${escHtml(meta.desc)}</div>
      <div class="fin-metrics">
        ${meta.boltz ? `<span class="fin-chip ${meta.boltzWarn ? 'warn' : 'ai'}">${escHtml(meta.boltz)}</span>` : ""}
        <span class="fin-chip ${escHtml(meta.mdClass || 'ok')}">${escHtml(mdTxt)}</span>
        <span class="fin-chip">Vina ${sc} kcal/mol</span>
      </div>
      <div class="fin-steps">${escHtml(t("finStepsDone"))}</div>
      <div class="fin-actions">
        <a class="btn-mini" href="observatory.html?target=${encodeURIComponent(found.target_id)}&amp;mol=${encodeURIComponent(id)}">${escHtml(t("btn3d"))}</a>
        ${hasDossier ? `<button type="button" class="btn-mini" onclick="openDossier('${escHtml(id)}')">${escHtml(t("btnDossier"))}</button>` : ""}
      </div>
    </div>`);
  }
  grid.innerHTML = cards.join("");
}

function renderLabReady() {
  const grid = document.getElementById("labReadyGrid");
  const negBox = document.getElementById("labNegBox");
  if (!grid || !negBox) return;
  const fr = (activeLang === "fr");

  const packs = [
    {
      name: "losmapimod",
      target: fr ? "15-PGDH · Repositionnement Phase 3" : "15-PGDH · Phase 3 Repurposing",
      statusCls: "stock",
      statusLabel: fr ? "🟢 En stock commercial" : "🟢 In stock (vendors)",
      sourcing: fr
        ? "PubChem CID 11552706 · Fournisseurs actifs vérifiés : MedChemExpress, Ambeed, LGC Standards, AChemBlock. InChIKey : <code>KKYABQBFGDZVNQ-UHFFFAOYSA-N</code>."
        : "PubChem CID 11552706 · Active catalog vendors: MedChemExpress, Ambeed, LGC Standards, AChemBlock. InChIKey: <code>KKYABQBFGDZVNQ-UHFFFAOYSA-N</code>.",
      assay: fr
        ? "Enzyme 15-PGDH humaine recombinante (substrat PGE2 + NAD+ -> fluorescence NADH 340/460 nm, 8 points). Contrôle positif : <strong>SW033291</strong> (IC50 1,5 nM). Vérifier la fenêtre vs p38 MAPK."
        : "Recombinant human 15-PGDH (PGE2 + NAD+ -> NADH fluorescence 340/460 nm, 8-point curve). Positive control: <strong>SW033291</strong> (IC50 1.5 nM). Counter-check p38 MAPK selectivity.",
      evidence: fr
        ? "Vina -9,92 kcal/mol · Boltz-2 86,6 % (ipTM 0,970, logIC50 -1,16) · MD 5 ns eau explicite 2,51 Å (100 % contacts)."
        : "Vina -9.92 kcal/mol · Boltz-2 86.6% (ipTM 0.970, logIC50 -1.16) · 5 ns explicit MD 2.51 Å (100% contacts).",
      actions: [
        { label: fr ? "👁️ Vue 3D" : "👁️ 3D View", href: "observatory.html?target=15pgdh&mol=15pgdh_BROAD_02565", ext: false },
        { label: fr ? "🛒 Fournisseurs PubChem ↗" : "🛒 PubChem Vendors ↗", href: "https://pubchem.ncbi.nlm.nih.gov/compound/11552706#section=Chemical-Vendors", ext: true }
      ]
    },
    {
      name: "AI_PERI_08",
      target: fr ? "15-PGDH · Design IA de novo" : "15-PGDH · AI De Novo Lead",
      statusCls: "custom",
      statusLabel: fr ? "🟡 Synthèse à façon" : "🟡 Custom synthesis",
      sourcing: fr
        ? "Molécule originale absente de PubChem (CID 0) et ChEMBL · Devis à la demande (Enamine / WuXi / Chemspace). SMILES : <code>O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1</code>."
        : "Novel structure absent from PubChem (CID 0) and ChEMBL · Custom synthesis quote (Enamine / WuXi / Chemspace). SMILES: <code>O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1</code>.",
      assay: fr
        ? "Même essai 15-PGDH recombinante (PGE2 + NAD+ -> NADH fluo) face à <strong>SW033291</strong> (IC50 1,5 nM) ; contrôler d'abord la solubilité aqueuse à pH 7,4 (-COO⁻)."
        : "Same recombinant 15-PGDH assay (PGE2 + NAD+ -> NADH fluo) vs <strong>SW033291</strong> (IC50 1.5 nM); verify pH 7.4 aqueous solubility (-COO⁻) first.",
      evidence: fr
        ? "Vina -10,97 kcal/mol · Boltz-2 81,3 % (ipTM 0,981, logIC50 -1,03) · MD 5 ns eau explicite 2,22 Å (52,5 contacts/frame vs SW033291 2,31 Å)."
        : "Vina -10.97 kcal/mol · Boltz-2 81.3% (ipTM 0.981, logIC50 -1.03) · 5 ns explicit MD 2.22 Å (52.5 contacts/frame vs SW033291 2.31 Å).",
      actions: [
        { label: fr ? "👁️ Vue 3D" : "👁️ 3D View", href: "observatory.html?target=15pgdh&mol=15pgdh_AI_PERI_08", ext: false },
        { label: fr ? "📄 JSON MD 5 ns ↗" : "📄 5 ns MD JSON ↗", href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/md_explicit_5ns_AI_PERI_08_COO.json", ext: true }
      ]
    },
    {
      name: "CD38_W3_02",
      target: fr ? "CD38 · Design IA de novo" : "CD38 · AI De Novo Lead",
      statusCls: "custom",
      statusLabel: fr ? "🟡 Synthèse à façon" : "🟡 Custom synthesis",
      sourcing: fr
        ? "Phtalazin-1(2H)-one inédite absente de PubChem (CID 0) et ChEMBL (0 match ≥ 75 %) · InChIKey : <code>LDGZDUQUNZDKDR-WKILWMFISA-N</code> · SMILES : <code>COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1</code>."
        : "Novel phthalazin-1(2H)-one absent from PubChem (CID 0) and ChEMBL (0 matches ≥ 75%) · InChIKey: <code>LDGZDUQUNZDKDR-WKILWMFISA-N</code> · SMILES: <code>COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1</code>.",
      assay: fr
        ? "CD38 humain recombinant (ectodomaine, substrat ε-NAD⁺ → fluorescence 300/410 nm, courbe 8 points). Contrôle positif : <strong>78c</strong> (IC50 ~5–7 nM). Comparer solubilité et stabilité vs 78c (cLogP 3,74 vs 4,35)."
        : "Recombinant human CD38 ectodomain (ε-NAD⁺ substrate → 300/410 nm fluorescence, 8-point curve). Positive control: <strong>78c</strong> (IC50 ~5–7 nM). Compare solubility & stability vs 78c (cLogP 3.74 vs 4.35).",
      evidence: fr
        ? "Boltz-2 apo 63,3 % (ipTM 0,941, logIC50 -1,51 ≈ 31 nM, GLU226 2,16 Å) · MD 5 ns eau explicite <strong>2,37 Å</strong> (fin 1,90 Å, 33,0 contacts vs 78c 2,63 Å / 23,0 contacts)."
        : "Boltz-2 apo 63.3% (ipTM 0.941, logIC50 -1.51 ≈ 31 nM, GLU226 2.16 Å) · 5 ns explicit MD <strong>2.37 Å</strong> (1.90 Å tail, 33.0 contacts vs 78c 2.63 Å / 23.0 contacts).",
      actions: [
        { label: fr ? "📄 JSON MD 5 ns ↗" : "📄 5 ns MD JSON ↗", href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/md_explicit_5ns_cd38_W3_02.json", ext: true },
        { label: fr ? "📄 Boltz-2 V3 ↗" : "📄 Boltz-2 W3 ↗", href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/cd38_wave3_boltz2_results.json", ext: true }
      ]
    },
    {
      name: "CHEMBL125343",
      target: fr ? "NLRP3 · Échafaudage inédit" : "NLRP3 · Novel Scaffold",
      statusCls: "custom",
      statusLabel: fr ? "🟡 Synthèse / Sourçage ChEMBL" : "🟡 Custom / ChEMBL Sourcing",
      sourcing: fr
        ? "PubChem CID 44351048 · 0 fournisseur actif listé sur PubChem → synthèse à façon ou sourçage ChEMBL. InChIKey : <code>ZMZIELBWSYWKMY-OLVCOQPYSA-N</code>."
        : "PubChem CID 44351048 · 0 active catalog vendors listed on PubChem → custom synthesis / ChEMBL sourcing. InChIKey: <code>ZMZIELBWSYWKMY-OLVCOQPYSA-N</code>.",
      assay: fr
        ? "Macrophages THP-1 ou BMDM (amorçage LPS + activation nigéricine, dosage IL-1β ELISA). Contrôle positif : <strong>MCC950</strong> (IC50 ~7,5 nM)."
        : "THP-1 or BMDM macrophages (LPS prime + nigericin trigger, IL-1β ELISA readout). Positive control: <strong>MCC950</strong> (IC50 ~7.5 nM).",
      evidence: fr
        ? "Vina -10,07 kcal/mol · Boltz-2 (+ADP) 61,7 % (ARG578 2,92 Å, ALA228 2,85 Å) · <strong>Avertissement MD 5 ns :</strong> tenue marginale (moy. 3,49 Å, fin 5,20 Å vs MCC950 2,44 Å)."
        : "Vina -10.07 kcal/mol · Boltz-2 (+ADP) 61.7% (ARG578 2.92 Å, ALA228 2.85 Å) · <strong>5 ns MD caveat:</strong> marginal stability (3.49 Å mean, 5.20 Å tail vs MCC950 2.44 Å).",
      actions: [
        { label: fr ? "👁️ Vue 3D" : "👁️ 3D View", href: "observatory.html?target=nlrp3&mol=nlrp3_CHEMBL125343", ext: false },
        { label: "PubChem ↗", href: "https://pubchem.ncbi.nlm.nih.gov/compound/44351048", ext: true },
        { label: fr ? "📄 JSON MD 5 ns ↗" : "📄 5 ns MD JSON ↗", href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/md_explicit_5ns_nlrp3_CHEMBL125343.json", ext: true }
      ]
    }
  ];

  grid.innerHTML = packs.map(p => `
    <div class="lab-card">
      <div class="lab-card-head">
        <div>
          <strong>${escHtml(p.name)}</strong>
          <div class="lab-target-tag">${escHtml(p.target)}</div>
        </div>
        <span class="lab-status ${p.statusCls}">${escHtml(p.statusLabel)}</span>
      </div>
      <div class="lab-kv">
        <div class="lab-kv-row"><strong>${fr ? "Disponibilité" : "Sourcing"} :</strong> ${p.sourcing}</div>
        <div class="lab-kv-row"><strong>${fr ? "Protocole paillasse" : "Assay protocol"} :</strong> ${p.assay}</div>
        <div class="lab-kv-row"><strong>${fr ? "Preuves &amp; limites" : "Evidence &amp; caveats"} :</strong> ${p.evidence}</div>
      </div>
      <div class="lab-actions">
        ${p.actions.map(a => `<a class="btn-mini" href="${escHtml(a.href)}"${a.ext ? ' target="_blank" rel="noopener noreferrer"' : ''}>${escHtml(a.label)}</a>`).join("")}
      </div>
    </div>
  `).join("");

  const negItems = [
    {
      title: fr ? "CD38 · CD38_W3_06 recalé en MD 5 ns" : "CD38 · CD38_W3_06 Demoted in 5 ns MD",
      desc: fr
        ? "1,5-Naphtyridinone à 69,9 % sous Boltz-2 (ipTM 0,962) mais tenue marginale en eau explicite 5 ns (moy. 3,49 Å, fin 3,68 Å) — écarté au profit de CD38_W3_02 (2,37 Å)."
        : "1,5-Naphthyridinone scored 69.9% in Boltz-2 (ipTM 0.962) yet drifted in 5 ns explicit water MD (3.49 Å mean, 3.68 Å tail) — transparently superseded by CD38_W3_02 (2.37 Å).",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/md_explicit_5ns_cd38_W3_06.json",
      ext: true
    },
    {
      title: fr ? "NLRP3 · Vagues 2 & 3 Boltz-2 : 0/15 retenus" : "NLRP3 · Boltz-2 Waves 2 & 3: 0/15 passed",
      desc: fr
        ? "Vague 2 BroadHub plafonne à 36,0 % (0/8) et Vague 3 Hit-to-Lead autour de CHEMBL125343 plafonne à 55,6 % (NLRP3_H2L_03) face à MCC950 (69,0 %)."
        : "Wave 2 BroadHub capped at 36.0% (0/8) and Wave 3 Hit-to-Lead around CHEMBL125343 capped at 55.6% (NLRP3_H2L_03) vs MCC950 (69.0%).",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/nlrp3_h2l_wave3_boltz2_results.json",
      ext: true
    },
    {
      title: fr ? "CD38 · BroadHub Launched : 0/8 retenus" : "CD38 · BroadHub Launched: 0/8 passed",
      desc: fr
        ? "1 374 médicaments approuvés dockés sur 4XJT/4XJS ; Boltz-2 valide 78c (87,8 %) et CHEMBL3426065 (81,4 %) mais plafonne les hits Vina à 39,2 % (drospirenone)."
        : "1,374 approved drugs docked on 4XJT/4XJS; Boltz-2 separated 78c (87.8%) & CHEMBL3426065 (81.4%) while capping Vina hits at 39.2% (drospirenone).",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/cd38_boltz2_level3b_results.json",
      ext: true
    },
    {
      title: fr ? "15-PGDH · Cas divergents documentés" : "15-PGDH · Documented Divergent Cases",
      desc: fr
        ? "Filgotinib (MD 1,50 Å mais rejeté par Boltz-2 à 31,1 %) et AI_PERI_07 (51,5 % Boltz-2, dérive MD 4,40 Å à 1 ns) exclus en toute transparence."
        : "Filgotinib (1.50 Å MD hold but rejected by Boltz-2 at 31.1%) and AI_PERI_07 (51.5% Boltz-2, drifted 4.40 Å at 1 ns MD) transparently excluded.",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/boltz2_level3b_results.json",
      ext: true
    }
  ];

  negBox.innerHTML = `
    <div class="lab-neg-title">${fr ? "⚠️ Benchmarks négatifs assumés (ce que nos filtres ont rejeté)" : "⚠️ Honest Negative Benchmarks (what our filters rejected)"}</div>
    <div class="lab-neg-sub">${fr
      ? "Pour éviter aux labos de gaspiller des réactifs, chaque vague négative et chaque divergence entre docking Vina, Boltz-2 et MD est publiée brute."
      : "To save labs from testing false positives, every negative wave and Vina vs. Boltz-2 vs. MD disagreement is published openly."
    }</div>
    <div class="lab-neg-grid">
      ${negItems.map(item => `
        <a class="lab-neg-item" href="${escHtml(item.href)}"${item.ext ? ' target="_blank" rel="noopener noreferrer"' : ''}>
          <strong>${escHtml(item.title)} ↗</strong>
          <span>${escHtml(item.desc)}</span>
        </a>
      `).join("")}
    </div>
  `;
}

function renderBenchmarks() {
  const wrap = document.getElementById("benchmarksWrap");
  if (!wrap) return;
  const fr = (activeLang === "fr");
  const rows = [
    {
      target: "15-PGDH",
      pillar: fr ? "Régénération musculaire" : "Muscle regeneration",
      setup: "<code>9PFL / 9PFM</code> + <code>NAD+</code>",
      auroc: "<span class='badge ok'>0.7679 (PASS)</span>",
      boltz: fr ? "SW033291 : 93,6 % · ipTM 0,989" : "SW033291: 93.6% · ipTM 0.989",
      outcome: fr
        ? "<strong>2 finalistes validés</strong> (<code>losmapimod</code> 86,6 %, <code>AI_PERI_08</code> 81,3 % · MD 5 ns OK)"
        : "<strong>2 validated leads</strong> (<code>losmapimod</code> 86.6%, <code>AI_PERI_08</code> 81.3% · 5 ns MD OK)"
    },
    {
      target: "NLRP3",
      pillar: fr ? "Inflammaging (IL-1β)" : "Inflammaging (IL-1β)",
      setup: "<code>7ALV / 7PZC</code> + <code>ADP</code>",
      auroc: "<span class='badge ok'>0.7192 (PASS)</span>",
      boltz: fr ? "MCC950 (+ADP) : 69,0 % · 2,44 Å" : "MCC950 (+ADP): 69.0% · 2.44 Å",
      outcome: fr
        ? "<code>CHEMBL125343</code> 61,7 % (MD marginale 3,49 Å / fin 5,20 Å) ; Vague 2 : 0/8 · H2L V3 max 55,6 %"
        : "<code>CHEMBL125343</code> 61.7% (marginal MD 3.49 Å / 5.20 Å tail); Wave 2: 0/8 · H2L W3 max 55.6%"
    },
    {
      target: "CD38",
      pillar: fr ? "Métabolisme &amp; NAD+" : "Metabolism &amp; NAD+",
      setup: "<code>4XJT+NA7 / 4XJS+HSX</code> (Vina) · <code>apo</code> (Boltz-2)",
      auroc: "<span class='badge ok'>0.7128 (EF10% 2.46×)</span>",
      boltz: fr ? "78c : 87,8 % (MD 2,63 Å) · CHEMBL3426065 : 81,4 %" : "78c: 87.8% (MD 2.63 Å) · CHEMBL3426065: 81.4%",
      outcome: fr
        ? "<strong>1 finaliste validé</strong> (<code>CD38_W3_02</code> 63,3 % · MD 5 ns 2,37 Å / fin 1,90 Å) ; BroadHub 0/8, <code>W3_06</code> 69,9 % recalé en MD (3,68 Å)"
        : "<strong>1 validated finalist</strong> (<code>CD38_W3_02</code> 63.3% · 5 ns MD 2.37 Å / 1.90 Å tail); BroadHub 0/8, <code>W3_06</code> 69.9% drifted in MD (3.68 Å)"
    },
    {
      target: "SIRT2",
      pillar: fr ? "Neuroprotection" : "Neuroprotection",
      setup: "<code>4RMG / 5DY4</code> + <code>NAD+</code>",
      auroc: "<span class='badge bad'>0.6921 (BLOCKED)</span>",
      boltz: "—",
      outcome: fr ? "Criblage suspendu (sous le seuil AUROC 0,70)" : "Halted (below 0.70 AUROC cutoff)"
    },
    {
      target: "cGAS",
      pillar: "Inflammaging (STING)",
      setup: "<code>9ELX / 9MDC</code> + <code>ANP / Mn²⁺</code>",
      auroc: "<span class='badge bad'>0.6437 (BLOCKED)</span>",
      boltz: "—",
      outcome: fr ? "Criblage suspendu (poche ouverte trop bruitée en Vina)" : "Halted (open pocket too noisy in Vina)"
    },
    {
      target: "USP7",
      pillar: fr ? "Sénolytique" : "Senolytic",
      setup: "<code>5N9T / 6F5H</code>",
      auroc: "<span class='badge bad'>0.5464 (BLOCKED)</span>",
      boltz: "—",
      outcome: fr ? "Criblage suspendu (séparation actifs/leurres insuffisante)" : "Halted (insufficient active/decoy separation)"
    }
  ];

  wrap.innerHTML = `
    <table class="bench-table">
      <thead>
        <tr>
          <th>${fr ? "Cible" : "Target"}</th>
          <th>${fr ? "Structure &amp; Cofacteur" : "Structure &amp; Cofactor"}</th>
          <th>${fr ? "Benchmark Vina" : "Vina Benchmark"}</th>
          <th>${fr ? "Étalon Boltz-2" : "Boltz-2 Control"}</th>
          <th>${fr ? "Verdict &amp; Résultat" : "Honest Outcome"}</th>
        </tr>
      </thead>
      <tbody>
        ${rows.map(r => `
          <tr>
            <td><strong>${escHtml(r.target)}</strong><div class="mol-sub">${r.pillar}</div></td>
            <td>${r.setup}</td>
            <td>${r.auroc}</td>
            <td>${escHtml(r.boltz)}</td>
            <td>${r.outcome}</td>
          </tr>
        `).join("")}
      </tbody>
    </table>
  `;
}

function renderNlrp3Summary() {
  if (!DATA) return;
  const nlrp3 = (DATA.targets || []).find(trg => trg.target_id === "nlrp3");
  const metaEl = document.getElementById("nlrp3LiveMeta");
  if (!nlrp3 || !metaEl) return;
  const fr = (activeLang === "fr");
  const pearls = nlrp3.pearls || [];
  const audited = pearls.filter(p => !!p.audit_verdict).length;
  const mdCount = pearls.filter(p => !!p.md_verdict).length;
  metaEl.innerHTML = [
    `<span class="badge ok">AUROC ${nlrp3.auroc ?? '-'}</span>`,
    `<span class="fin-chip">${(nlrp3.docked_count || 0).toLocaleString()} ${fr ? 'dockés' : 'docked'}</span>`,
    `<span class="fin-chip ok">${pearls.length} ${fr ? 'perles 3D' : '3D hits'}</span>`,
    `<span class="fin-chip ai">${audited}/${pearls.length} ${fr ? 'auditées IA' : 'AI audited'}</span>`,
    `<span class="fin-chip">${mdCount} GPU MD</span>`
  ].join("");
}

function onLangChanged() {
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderFinalists();
  renderLabReady();
  renderBenchmarks();
  renderNlrp3Summary();
}

function init() {
  applyStaticI18n();
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderFinalists();
  renderLabReady();
  renderBenchmarks();
  renderNlrp3Summary();
  refreshTargetTotals();
}

window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def write_site_html() -> None:
    """Render docs/index.html, docs/observatory.html, and docs/results.html."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    desk_url, desk_key = get_desk_config()
    pages = {
        "index.html": _build_index_html(),
        "observatory.html": _build_observatory_html(),
        "results.html": _build_results_html(),
    }
    for fname, raw_html in pages.items():
        rendered = (
            raw_html
            .replace("__OAD_DESK_URL__", json.dumps(desk_url))
            .replace("__OAD_DESK_KEY__", json.dumps(desk_key))
        )
        (DOCS_DIR / fname).write_text(rendered, encoding="utf-8")


write_index_html = write_site_html


def main() -> None:
    parser = argparse.ArgumentParser(description="Build OpenAgingLab static 3D observatory.")
    parser.add_argument("--html-only", action="store_true", help="Regenerate HTML pages without touching data.json/site_data.js.")
    args = parser.parse_args()
    if args.html_only:
        write_site_html()
    else:
        build_site()
    print(f"[site] Built {DOCS_DIR / 'index.html'}, {DOCS_DIR / 'observatory.html'}, {DOCS_DIR / 'results.html'}")


if __name__ == "__main__":
    main()

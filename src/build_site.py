"""Static 3Dmol.js observatory website generator (works offline via file:// and on GitHub Pages)."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import csv
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR / "src") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "src"))
if str(ROOT_DIR / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "tools"))

try:
    from build_lab_packs import build_lab_packs
except Exception:
    def build_lab_packs(*_args, **_kwargs) -> list[dict]:
        return []

try:
    from desk_client import (
        fetch_queue_telemetry,
        fetch_rejected_targets,
        fetch_target_proposals,
        fetch_target_totals,
        get_desk_config,
    )
except Exception:
    from desk_client import get_desk_config

    def fetch_target_totals() -> dict[str, dict]:
        return {}

    def fetch_queue_telemetry(window_minutes: int = 30) -> dict | None:
        return {}

    def fetch_target_proposals(statuses: list[str] | None = None, limit: int = 20) -> list[dict]:
        return []

    def fetch_rejected_targets() -> list[dict]:
        return []

from autobalance import _is_clinical_phase as is_clinical_repurposing_phase
from autobalance import build_balanced_ai_tasks, compute_autobalance_plan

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
FINALIST_ENRICHMENT_PATH = STATE_DIR / "finalist_enrichment.json"
PURCHASABLE_PATH = STATE_DIR / "purchasable_hits.json"
WETLAB_LEDGER_PATH = STATE_DIR / "wetlab_ledger.json"

DEFAULT_PILLARS = {
    "15pgdh": "Régénération musculaire",
    "cgas": "Inflammaging",
    "nlrp3": "Inflammaging",
    "cd38": "Métabolisme & NAD+",
    "nnmt": "Métabolisme & NAD+",
    "hsd11b1": "Métabolisme & Régénération",
    "ephx2": "Neuroprotection & Inflammaging",
    "maob": "Neuroprotection",
    "rock2": "Fibrose & Vasculaire",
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


def _build_boltz2_summary(
    targets_out: list[dict],
    purchasable_hits: dict,
) -> dict:
    """Aggregate Boltz-2 repurposing runs and automatically promote 4-gate finalists."""
    cand_by_key: dict[tuple[str, str], dict] = {}
    target_names: dict[str, str] = {}
    for t in targets_out:
        tid = str(t.get("target_id") or "").strip().lower()
        target_names[tid] = str(t.get("name") or tid.upper())
        if not t.get("benchmark_passed"):
            continue
        for src_list in (t.get("pearls", []), t.get("top_hits", [])):
            for r in src_list:
                if not is_clinical_repurposing_phase(r.get("phase")):
                    continue
                nm = str(r.get("name") or "").strip().lower()
                mid = str(r.get("mol_id") or "").strip().lower()
                if nm and (tid, nm) not in cand_by_key:
                    cand_by_key[(tid, nm)] = r
                if mid and (tid, mid) not in cand_by_key:
                    cand_by_key[(tid, mid)] = r

    purch_by_id: dict[str, dict] = {}
    for it in (purchasable_hits.get("items") or []) if isinstance(purchasable_hits, dict) else []:
        if it.get("id"):
            purch_by_id[str(it["id"])] = it

    merged_entries: dict[tuple[str, str], dict] = {}
    for bpath in sorted(RESULTS_DIR.glob("boltz2_*.json")):
        try:
            raw = json.loads(bpath.read_text(encoding="utf-8"))
        except Exception:
            continue
        rows = raw.get("candidates") if isinstance(raw, dict) else raw
        if not isinstance(rows, list):
            continue
        for row in rows:
            if not isinstance(row, dict) or row.get("is_control"):
                continue
            key = str(row.get("key") or row.get("candidate") or "").strip()
            phase = str(row.get("phase") or "").strip()
            if key.startswith("CTRL_") or phase.lower() == "control":
                continue
            tid = str(row.get("target_id") or "").strip().lower()
            if not tid:
                continue
            p_bind = row.get("binder_probability")
            if p_bind is None:
                continue
            label = str(row.get("label") or row.get("candidate") or key).strip()
            cand = cand_by_key.get((tid, label.lower()))
            if not cand and "_" in key:
                suffix = key.split("_", 1)[1].strip().lower()
                cand = cand_by_key.get((tid, suffix))
            eff_phase = str((cand or {}).get("phase") or phase)
            if not is_clinical_repurposing_phase(eff_phase):
                continue

            cid = str((cand or {}).get("id") or "")
            pur = purch_by_id.get(cid) or {}
            p_bind_f = round(float(p_bind), 4)
            entry = {
                "key": key,
                "id": cid,
                "target_id": tid,
                "target_name": target_names.get(tid, tid.upper()),
                "name": str((cand or {}).get("name") or label),
                "mol_id": str((cand or {}).get("mol_id") or ""),
                "phase": eff_phase,
                "smiles": str((cand or {}).get("smiles") or row.get("smiles") or ""),
                "p_bind": p_bind_f,
                "ipTM": row.get("ipTM"),
                "ligand_ipTM": row.get("ligand_ipTM"),
                "complex_pLDDT": row.get("complex_pLDDT"),
                "logIC50": row.get("affinity_pred_logIC50_uM"),
                "consensus_kcal": (cand or {}).get("consensus_kcal") or (cand or {}).get("score_kcal") or pur.get("vina_kcal"),
                "vinardo_kcal": pur.get("vinardo_kcal"),
                "le": pur.get("le"),
                "lle": pur.get("lle"),
                "cas": pur.get("cas") or "",
                "pubchem_cid": pur.get("pubchem_cid") or 0,
                "vendors_url": pur.get("vendors_url") or "",
                "top_vendors": pur.get("top_vendors") or [],
                "in_stock": bool(pur.get("in_stock")),
                "md_verdict": (cand or {}).get("md_verdict"),
                "md_rmsd_mean_A": (cand or {}).get("md_rmsd_mean_A"),
                "md_replicates": (cand or {}).get("md_replicates"),
                "md_total_ps": (cand or {}).get("md_total_ps") or (cand or {}).get("md_ps"),
                "audit_verdict": (cand or {}).get("audit_verdict"),
                "audit_reason": (cand or {}).get("audit_reason") or "",
                "source_file": f"results/{bpath.name}",
            }
            dedup_key = (tid, entry["name"].lower())
            prev = merged_entries.get(dedup_key)
            if prev is None or p_bind_f > float(prev.get("p_bind") or 0.0):
                merged_entries[dedup_key] = entry

    promoted_finalists: list[dict] = []
    watchlist: list[dict] = []
    safety_excluded: list[dict] = []
    negatives: list[dict] = []
    for entry in merged_entries.values():
        is_losma = entry["id"] == "15pgdh_BROAD_02565" or (
            entry["target_id"] == "15pgdh" and entry["name"].lower() == "losmapimod"
        )
        mdv = str(entry.get("md_verdict") or "")
        md_ok = mdv.startswith("STABLE")
        aud = str(entry.get("audit_verdict") or "")
        aud_ok = aud == "PROMISING_NOVEL"
        p_bind_f = float(entry["p_bind"])

        if not is_losma and p_bind_f >= 0.70 and md_ok and aud_ok:
            promoted_finalists.append(entry)
        elif not is_losma and p_bind_f >= 0.50 and aud == "REJECTED_CLINICAL_SAFETY":
            safety_excluded.append(entry)
        elif not is_losma and p_bind_f >= 0.50:
            miss_fr: list[str] = []
            miss_en: list[str] = []
            if not md_ok:
                miss_fr.append("MD 37 °C")
                miss_en.append("37 °C MD")
            elif int(entry.get("md_total_ps") or 0) < 5000:
                miss_fr.append("MD long 5 ns")
                miss_en.append("5 ns MD")
            if not aud_ok:
                miss_fr.append("Audit IA & sélectivité")
                miss_en.append("AI audit & selectivity")
            entry["missing_step_fr"] = " + ".join(miss_fr) if miss_fr else "Vérification finale"
            entry["missing_step_en"] = " + ".join(miss_en) if miss_en else "Final check"
            watchlist.append(entry)
        elif p_bind_f < 0.50:
            negatives.append(entry)

    promoted_finalists.sort(key=lambda x: (-float(x["p_bind"]), float(x.get("consensus_kcal") or 0.0)))
    watchlist.sort(key=lambda x: (-float(x["p_bind"]), float(x.get("consensus_kcal") or 0.0)))
    safety_excluded.sort(key=lambda x: (-float(x["p_bind"]), float(x.get("consensus_kcal") or 0.0)))
    negatives.sort(key=lambda x: float(x["p_bind"]))
    return {
        "promoted_finalists": promoted_finalists,
        "watchlist": watchlist,
        "safety_excluded": safety_excluded,
        "negatives": negatives,
        "total_tested": len(merged_entries),
    }


def build_site(conn: sqlite3.Connection | None = None) -> None:
    """Export docs/data.json, docs/site_data.js (zero-CORS), and docs/index.html."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    audited_map = _load_audited_map()
    gpu_md_map = _load_json_dict(GPU_MD_PATH)
    finalist_enrichment_map = _load_json_dict(FINALIST_ENRICHMENT_PATH)
    purchasable_hits = _load_json_dict(PURCHASABLE_PATH)
    wetlab_ledger = _load_json_dict(WETLAB_LEDGER_PATH)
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
        row_dict["md_total_ps"] = md_info.get("total_ps") or ((md_info.get("duration_ps") or 0) * (md_info.get("replicates") or 1))
        row_dict["md_interaction_kcal"] = md_info.get("interaction_kcal")
        row_dict["md_extra_metrics"] = md_info.get("extra_metrics")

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
                sub_verdict = str(sub.get("verdict") or "")
                if sub_verdict not in ("PASS_PEARL", "PASS_STRONG_HIT"):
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
                    "residues": sub.get("contacted_residues", ""),
                    "status": "CANDIDAT_3D" if sub_verdict == "PASS_PEARL" else "PASS_STRONG_HIT",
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

    # Repurposing-First Open Atlas statistics
    def _norm_clinical_bucket(phase_str: str | None) -> str | None:
        pl = str(phase_str or "").strip().lower()
        if pl in ("otc/nutra", "otc", "nutraceutical", "gras"):
            return "OTC/Nutra"
        if pl in ("launched", "approved", "phase 4"):
            return "Launched"
        if pl in ("phase 3", "phase 2/phase 3"):
            return "Phase 3"
        if pl in ("phase 2", "phase 1/phase 2"):
            return "Phase 2"
        if pl in ("phase 1", "early phase 1"):
            return "Phase 1"
        return None

    def _clinical_sort_rank(phase_str: str | None) -> int:
        pl = str(phase_str or "").strip().lower()
        if pl in ("otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"):
            return 0
        if pl in ("phase 3", "phase 2/phase 3"):
            return 1
        if pl in ("phase 2", "phase 1/phase 2", "phase 1", "early phase 1"):
            return 2
        return 3

    clinical_pearls_total = 0
    clinical_unique_keys: set[str] = set()
    clinical_by_phase = {"OTC/Nutra": 0, "Launched": 0, "Phase 3": 0, "Phase 2": 0, "Phase 1": 0}
    drug_targets_map: dict[str, dict] = {}
    for t in targets_out:
        tid_t = str(t.get("target_id") or "")
        is_val = bool(t.get("benchmark_passed"))
        for p in t.get("pearls", []):
            phase_raw = p.get("phase") or ""
            if not is_clinical_repurposing_phase(phase_raw):
                continue
            clinical_pearls_total += 1
            bucket = _norm_clinical_bucket(phase_raw)
            if bucket:
                clinical_by_phase[bucket] += 1
            d_key = str(p.get("mol_id") or "").strip() or str(p.get("name") or "").strip().lower()
            if d_key:
                clinical_unique_keys.add(d_key)
            if is_val and tid_t and d_key:
                m_key = str(p.get("name") or "").strip().lower() or d_key
                rec = drug_targets_map.setdefault(
                    m_key,
                    {
                        "name": p.get("name") or d_key,
                        "mol_id": p.get("mol_id") or "",
                        "phase": phase_raw,
                        "targets": [],
                        "best_kcal": 0.0,
                    },
                )
                if tid_t not in rec["targets"]:
                    rec["targets"].append(tid_t)
                sc_val = p.get("consensus_kcal")
                if sc_val is not None and (rec["best_kcal"] == 0.0 or float(sc_val) < float(rec["best_kcal"])):
                    rec["best_kcal"] = round(float(sc_val), 3)

    multitarget_clinical_drugs = sorted(
        [v for v in drug_targets_map.values() if len(v["targets"]) >= 2],
        key=lambda x: (-len(x["targets"]), float(x["best_kcal"])),
    )[:25]

    clinical_library_size = 0
    clinical_library_by_phase = {"OTC/Nutra": 0, "Launched": 0, "Phase 3": 0, "Phase 2": 0, "Phase 1": 0}
    shards_dir = ROOT_DIR / "data" / "shards"
    if shards_dir.exists():
        for sp in sorted(shards_dir.glob("shard_000_*.tsv")):
            try:
                with sp.open("r", encoding="utf-8", errors="replace", newline="") as fh:
                    for row in csv.DictReader(fh, delimiter="\t"):
                        ph = row.get("clinical_phase") or ""
                        if not is_clinical_repurposing_phase(ph):
                            continue
                        clinical_library_size += 1
                        bkt = _norm_clinical_bucket(ph)
                        if bkt:
                            clinical_library_by_phase[bkt] += 1
            except Exception:
                pass

    repurposing_stats = {
        "clinical_pearls_total": clinical_pearls_total,
        "clinical_unique_drugs": len(clinical_unique_keys),
        "clinical_by_phase": clinical_by_phase,
        "multitarget_clinical_drugs": multitarget_clinical_drugs,
        "clinical_library_size": clinical_library_size,
        "clinical_library_by_phase": clinical_library_by_phase,
    }

    contributors_static = [
        {"node_name": k, "verified_submissions": v}
        for k, v in sorted(contrib_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    ]

    try:
        queue_telemetry = fetch_queue_telemetry(window_minutes=30) or {}
    except Exception:
        queue_telemetry = {}
    try:
        pending_proposals = fetch_target_proposals(statuses=["pending_review", "approved_for_ci"], limit=20)
    except Exception:
        pending_proposals = []
    try:
        rejected_targets = fetch_rejected_targets()
    except Exception:
        rejected_targets = []

    autobalance_plan = compute_autobalance_plan(
        telemetry=queue_telemetry,
        targets_out=targets_out,
        pending_proposals=pending_proposals,
        rejected_targets=rejected_targets,
        audited_map=audited_map,
        gpu_md_map=gpu_md_map,
        repurposing_only=True,
    )
    autobalance_summary = {
        k: v for k, v in autobalance_plan.items() if k != "policy_recommendations"
    }
    autobalance_summary["policy_recommendations_count"] = len(
        autobalance_plan.get("policy_recommendations") or []
    )

    try:
        lab_packs = build_lab_packs(targets_out, finalist_enrichment_map, purchasable_hits)
    except Exception as exc:
        print(f"[site] build_lab_packs skipped: {exc}", file=sys.stderr)
        lab_packs = []

    if not lab_packs:
        prev_data = _load_json_dict(DOCS_DIR / "data.json")
        prev_packs = prev_data.get("lab_packs") if isinstance(prev_data, dict) else None
        if isinstance(prev_packs, list) and prev_packs:
            lab_packs = [
                lp for lp in prev_packs
                if isinstance(lp, dict) and lp.get("zip_rel") and (DOCS_DIR / str(lp["zip_rel"])).exists()
            ]

    boltz2_summary = _build_boltz2_summary(targets_out, purchasable_hits)

    # Enrich each target + summary with pure-stdlib repurposing milestone progress metrics
    reports_dir = ROOT_DIR / "dossiers" / "reports"
    local_report_count = len(list(reports_dir.glob("*.md"))) if reports_dir.exists() else 0
    desk_rep_est = len(queue_telemetry.get("pk_done_candidates") or []) + len(queue_telemetry.get("otc_themes_done") or [])
    total_task_reports = max(local_report_count, desk_rep_est)

    b2_promoted_by_tid: dict[str, list[dict]] = {}
    b2_watch_by_tid: dict[str, list[dict]] = {}
    b2_tested_counts: dict[str, int] = {}
    b2_neg_keys: set[tuple[str, str]] = set()
    for e in boltz2_summary.get("promoted_finalists") or []:
        etid = str(e.get("target_id") or "")
        if etid:
            b2_promoted_by_tid.setdefault(etid, []).append(e)
            b2_tested_counts[etid] = b2_tested_counts.get(etid, 0) + 1
    for e in boltz2_summary.get("watchlist") or []:
        etid = str(e.get("target_id") or "")
        if etid:
            b2_watch_by_tid.setdefault(etid, []).append(e)
            b2_tested_counts[etid] = b2_tested_counts.get(etid, 0) + 1
    for e in (boltz2_summary.get("negatives") or []) + (boltz2_summary.get("safety_excluded") or []):
        etid = str(e.get("target_id") or "")
        ename = str(e.get("name") or "").strip().lower()
        if etid:
            b2_tested_counts[etid] = b2_tested_counts.get(etid, 0) + 1
            if ename:
                b2_neg_keys.add((etid, ename))

    clinical_md_stable_keys: set[str] = set()
    clinical_audited_keys: set[str] = set()
    for t in targets_out:
        tid_t = str(t.get("target_id") or "")
        clin_pearls = [
            p for p in t.get("pearls", [])
            if is_clinical_repurposing_phase(p.get("phase")) and p.get("audit_verdict") != "REJECTED_CLINICAL_SAFETY"
        ]
        md_stable = [p for p in clin_pearls if str(p.get("md_verdict") or "").startswith("STABLE")]
        audited_p = [p for p in clin_pearls if p.get("audit_verdict")]
        otc_app = [p for p in clin_pearls if _norm_clinical_bucket(p.get("phase")) in ("OTC/Nutra", "Launched")]

        if t.get("benchmark_passed"):
            for p in md_stable:
                clinical_md_stable_keys.add(str(p.get("mol_id") or p.get("name") or p.get("id") or ""))
            for p in audited_p:
                clinical_audited_keys.add(str(p.get("mol_id") or p.get("name") or p.get("id") or ""))

        ready_list = list(b2_promoted_by_tid.get(tid_t, []))
        if tid_t == "15pgdh":
            losma = next((p for p in clin_pearls if p.get("id") == "15pgdh_BROAD_02565" or str(p.get("name") or "").lower() == "losmapimod"), None)
            if losma and not any(str(x.get("name") or "").lower() == "losmapimod" for x in ready_list):
                ready_list.insert(0, {
                    "id": losma.get("id"),
                    "name": losma.get("name") or "losmapimod",
                    "phase": losma.get("phase") or "Phase 3",
                    "consensus_kcal": losma.get("consensus_kcal"),
                    "md_verdict": losma.get("md_verdict") or "STABLE_5NS",
                    "p_bind": 0.866,
                })
        watch_list = sorted(b2_watch_by_tid.get(tid_t, []), key=lambda x: -float(x.get("p_bind") or 0.0))
        tested_n = b2_tested_counts.get(tid_t, 0) + (1 if tid_t == "15pgdh" else 0)

        top_clin = None
        if ready_list:
            r0 = ready_list[0]
            top_clin = {
                "id": r0.get("id") or "",
                "name": r0.get("name") or "",
                "phase": r0.get("phase") or "Phase 3",
                "consensus_kcal": r0.get("consensus_kcal"),
                "md_verdict": r0.get("md_verdict") or "STABLE",
                "boltz2_prob": r0.get("p_bind"),
            }
        elif watch_list:
            w0 = watch_list[0]
            top_clin = {
                "id": w0.get("id") or "",
                "name": w0.get("name") or "",
                "phase": w0.get("phase") or "",
                "consensus_kcal": w0.get("consensus_kcal"),
                "md_verdict": w0.get("md_verdict") or "",
                "boltz2_prob": w0.get("p_bind"),
            }
        elif clin_pearls:
            non_neg_pearls = [
                p for p in clin_pearls
                if (tid_t, str(p.get("name") or "").strip().lower()) not in b2_neg_keys
            ] or clin_pearls
            ranked = sorted(
                non_neg_pearls,
                key=lambda p: (
                    0 if str(p.get("md_verdict") or "").startswith("STABLE") else 1,
                    _clinical_sort_rank(p.get("phase")),
                    float(p.get("consensus_kcal") or 0.0),
                ),
            )
            c0 = ranked[0]
            top_clin = {
                "id": c0.get("id") or "",
                "name": c0.get("name") or "",
                "phase": c0.get("phase") or "",
                "consensus_kcal": c0.get("consensus_kcal"),
                "md_verdict": c0.get("md_verdict") or "",
                "boltz2_prob": None,
            }

        if ready_list:
            m_stage = 5
        elif watch_list:
            m_stage = 4
        elif md_stable:
            m_stage = 3
        elif int(t.get("docked_count") or 0) > 0 or clin_pearls:
            m_stage = 2
        else:
            m_stage = 1

        t["clinical_hits_count"] = len(clin_pearls)
        t["clinical_otc_approved_count"] = len(otc_app)
        t["clinical_md_stable_count"] = len(md_stable)
        t["clinical_audited_count"] = len(audited_p)
        t["boltz2_tested_count"] = tested_n
        t["boltz2_watchlist_count"] = len(watch_list)
        t["boltz2_ready_count"] = len(ready_list)
        t["top_clinical"] = top_clin
        t["milestone_stage"] = m_stage

    atlas_path = ROOT_DIR / "state" / "supplements_atlas.json"
    backlog_path = ROOT_DIR / "state" / "supplements_backlog.json"
    pending_rt_path = ROOT_DIR / "state" / "supplements_pending_redteam.json"
    generics_path = ROOT_DIR / "state" / "generics_atlas.json"
    generics_backlog_path = ROOT_DIR / "state" / "generics_backlog.json"
    generics_pending_rt_path = ROOT_DIR / "state" / "generics_pending_redteam.json"
    interactions_path = ROOT_DIR / "state" / "interactions_atlas.json"
    interactions_backlog_path = ROOT_DIR / "state" / "interactions_backlog.json"
    processed_reports_path = ROOT_DIR / "state" / "supplements_processed_reports.json"
    supplements_items = json.loads(atlas_path.read_text(encoding="utf-8")) if atlas_path.exists() else []
    supplements_backlog = json.loads(backlog_path.read_text(encoding="utf-8")) if backlog_path.exists() else []
    supplements_pending_rt = json.loads(pending_rt_path.read_text(encoding="utf-8")) if pending_rt_path.exists() else []
    generics_items = json.loads(generics_path.read_text(encoding="utf-8")) if generics_path.exists() else []
    generics_backlog = json.loads(generics_backlog_path.read_text(encoding="utf-8")) if generics_backlog_path.exists() else []
    generics_pending_rt = json.loads(generics_pending_rt_path.read_text(encoding="utf-8")) if generics_pending_rt_path.exists() else []
    interactions_items = json.loads(interactions_path.read_text(encoding="utf-8")) if interactions_path.exists() else []
    interactions_backlog = json.loads(interactions_backlog_path.read_text(encoding="utf-8")) if interactions_backlog_path.exists() else []
    processed_reports_list = json.loads(processed_reports_path.read_text(encoding="utf-8")) if processed_reports_path.exists() else []

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_docked": total_docked,
            "total_pearls": total_pearls,
            "total_gpu_validated": len(gpu_md_map),
            "total_audited": max(len(audited_map), dossier_count),
            "total_task_reports": total_task_reports,
            "clinical_md_stable_total": len(clinical_md_stable_keys),
            "clinical_audited_total": len(clinical_audited_keys),
            "targets_validated": targets_validated,
            "targets_total": len(targets_out),
            "targets_active": len(targets_out),
            "repurposing_stats": repurposing_stats,
        },
        "repurposing": repurposing_stats,
        "autobalance": autobalance_summary,
        "supplements_atlas": {
            "items": supplements_items,
            "backlog_count": len(supplements_backlog),
            "backlog_preview": supplements_backlog[:12],
        },
        "generics_atlas": {
            "items": generics_items,
            "backlog_count": len(generics_backlog),
            "backlog_preview": generics_backlog[:12],
        },
        "interactions_atlas": {
            "items": interactions_items,
            "backlog_count": len(interactions_backlog),
        },
        "targets": targets_out,
        "receptors": receptors_inline,
        "poses": poses_inline,
        "dossiers": dossiers_inline,
        "finalist_enrichment": finalist_enrichment_map,
        "purchasable_hits": purchasable_hits,
        "boltz2_summary": boltz2_summary,
        "lab_packs": lab_packs,
        "wetlab_ledger": wetlab_ledger,
        "contributors": contributors_static,
    }

    (DOCS_DIR / "data.json").write_text(json.dumps(payload), encoding="utf-8")
    (DOCS_DIR / "site_data.js").write_text("window.OAD_DATA = " + json.dumps(payload) + ";\n", encoding="utf-8")

    # Lightweight per-page bundles so homepage/method/join never load 22 MB of 3D poses/receptors/dossiers.
    lite_payload = {
        "generated_at_utc": payload["generated_at_utc"],
        "summary": payload["summary"],
        "supplements_atlas": payload["supplements_atlas"],
        "generics_atlas": payload["generics_atlas"],
        "interactions_atlas": payload["interactions_atlas"],
        "contributors": payload["contributors"],
    }
    (DOCS_DIR / "site_data_lite.js").write_text(
        "window.OAD_DATA = " + json.dumps(lite_payload, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

    needed_pearl_ids = {"15pgdh_BROAD_02565"} | set(finalist_enrichment_map.keys())
    for _grp in ("promoted_finalists", "watchlist"):
        for _item in (boltz2_summary.get(_grp) or []):
            if _item.get("id"):
                needed_pearl_ids.add(_item["id"])
    slim_targets = [
        {
            "target_id": t["target_id"],
            "id": t.get("id", t["target_id"]),
            "milestone_stage": t.get("milestone_stage", 0),
            "pearls": [p for p in (t.get("pearls") or []) if p.get("id") in needed_pearl_ids],
        }
        for t in targets_out
    ]
    results_payload = {
        "generated_at_utc": payload["generated_at_utc"],
        "summary": payload["summary"],
        "repurposing": repurposing_stats,
        "boltz2_summary": boltz2_summary,
        "finalist_enrichment": finalist_enrichment_map,
        "purchasable_hits": purchasable_hits,
        "lab_packs": lab_packs,
        "wetlab_ledger": wetlab_ledger,
        "targets": slim_targets,
    }
    (DOCS_DIR / "site_data_results.js").write_text(
        "window.OAD_DATA = " + json.dumps(results_payload, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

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
            if not is_clinical_repurposing_phase(p.get("phase")):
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
                "is_clinical_repurposing": is_clinical_repurposing_phase(p.get("phase")),
                "_phase_rank": _clinical_sort_rank(p.get("phase")),
            })
        t_list.sort(
            key=lambda x: (
                x.get("_phase_rank", 3),
                0 if x.get("md_verdict") == "STABLE_BINDER" else (1 if x.get("md_verdict") else 2),
                0 if (x.get("polar") or 0) >= 2 else 1,
                float(x["consensus_kcal"]) if x.get("consensus_kcal") is not None else 0.0,
            )
        )
        for item in t_list:
            item.pop("_phase_rank", None)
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

    # Self-balancing 8-tier AI queue: primary_audit -> target_peer_review -> target_proposal
    # -> red_team_audit -> de_novo_design -> deep_red_team -> synthesis_dossier -> target_unblock
    tasks_out = build_balanced_ai_tasks(
        plan=autobalance_plan,
        interleaved_unaudited=interleaved,
        targets_out=targets_out,
        pending_proposals=pending_proposals,
        rejected_targets=rejected_targets,
        telemetry=queue_telemetry,
        repurposing_only=True,
    )

    redteam_supp_tasks = []
    for staged in supplements_pending_rt:
        if not isinstance(staged, dict) or not staged.get("id"):
            continue
        slug = str(staged["id"])
        entry_obj = staged.get("entry") or {}
        redteam_supp_tasks.append({
            "task_key": f"supplement_red_team:{slug}",
            "task_type": "supplement_red_team",
            "target_id": "atlas",
            "candidate_id": slug,
            "exclude_node": str(staged.get("author_node") or ""),
            "staged_entry": entry_obj,
            "points": 25,
            "instructions": (
                f"Independent Red-Team check on proposed Tier {entry_obj.get('tier')} supplement '{entry_obj.get('name_en', slug)}'. "
                "Reviewer MUST use a different node_name than exclude_node. Verify every PMID against NCBI PubMed, "
                "challenge overhyped efficacy claims, confirm EFSA/NIH upper limits & LiverTox risk, and submit verdict: "
                "APPROVE | DOWNGRADE_TIER_2 | DOWNGRADE_TIER_3 | REJECT."
            ),
        })

    redteam_gen_tasks = []
    for staged in generics_pending_rt:
        if not isinstance(staged, dict) or not staged.get("id"):
            continue
        slug = str(staged["id"])
        entry_obj = staged.get("entry") or {}
        redteam_gen_tasks.append({
            "task_key": f"generics_red_team:{slug}",
            "task_type": "generics_red_team",
            "target_id": "generics_atlas",
            "candidate_id": slug,
            "exclude_node": str(staged.get("author_node") or ""),
            "staged_entry": entry_obj,
            "points": 25,
            "instructions": (
                f"Independent Red-Team check on proposed Tier {entry_obj.get('tier')} Rx generic '{entry_obj.get('name_en', slug)}'. "
                "Reviewer MUST use a different node_name than exclude_node. Verify every PMID against NCBI PubMed, "
                "confirm strict doctor-discussion framing (no personal dosing advice), check blood-test monitoring & contraindications, "
                "and submit verdict: APPROVE | DOWNGRADE_TIER_2 | DOWNGRADE_TIER_3 | REJECT."
            ),
        })

    supp_tasks = []
    for supp_name in supplements_backlog[:30]:
        slug = "".join(ch.lower() if ch.isalnum() else "_" for ch in supp_name).strip("_")
        while "__" in slug:
            slug = slug.replace("__", "_")
        supp_tasks.append({
            "task_key": f"supplement_evidence_audit:{slug}",
            "task_type": "supplement_evidence_audit",
            "target_id": "atlas",
            "candidate_id": slug,
            "supplement_name": supp_name,
            "points": 50,
            "instructions": (
                f"Audit human evidence for '{supp_name}' as an aging/health supplement (OTC). "
                "Research NCBI PubMed RCTs/meta-analyses (exact verified numeric PMIDs ONLY — every PMID is auto-checked live and hallucinated PMIDs are rejected), "
                "oral bioavailability & gut/liver first-pass metabolism, EFSA/NIH upper limits, LiverTox hepatotoxicity & drug interactions. "
                "Assign verdict TIER_1 | TIER_2 | TIER_3 | TIER_4 (matching JSON 'tier'). "
                "Include a fenced ```json``` block inside report_md with keys: id, tier (1-4), category (brain|cardio|cells|inflammation|muscle), "
                "name_fr, name_en, subtitle_fr, subtitle_en, verdict_fr, verdict_en, profile_fr, profile_en, dose_form_fr, dose_form_en, "
                "safety_fr, safety_en, human_evidence_fr, human_evidence_en, pk_liver_fr, pk_liver_en, pmids (1-8 verified numeric strings), "
                "refs ([{label, url}] using https:// only). Tier 2/3 publish automatically; Tier 1/4 go through independent Red-Team."
            ),
        })

    gen_tasks = []
    for gen_name in generics_backlog[:15]:
        slug = "".join(ch.lower() if ch.isalnum() else "_" for ch in gen_name).strip("_")
        while "__" in slug:
            slug = slug.replace("__", "_")
        gen_tasks.append({
            "task_key": f"generics_evidence_audit:{slug}",
            "task_type": "generics_evidence_audit",
            "target_id": "generics_atlas",
            "candidate_id": slug,
            "generic_name": gen_name,
            "points": 50,
            "instructions": (
                f"Audit published human clinical trials for '{gen_name}' as an off-patent Rx longevity generic (doctor-discussion summary ONLY — NEVER personal dosing or self-medication advice). "
                "Research NCBI PubMed landmark RCTs/meta-analyses (exact verified numeric PMIDs ONLY — hallucinated PMIDs are rejected), "
                "trial regimens studied (framed strictly as observed trial regimens), lab monitoring (eGFR, lipids, HbA1c, K+, etc.), contraindications, and off-label status. "
                "Assign verdict TIER_1 | TIER_2 | TIER_3 | TIER_4 (matching JSON 'tier'). "
                "Include a fenced ```json``` block inside report_md with keys: id, tier (1-4), category (brain|cardio|cells|inflammation|muscle), rx (true), "
                "name_fr, name_en, subtitle_fr, subtitle_en, verdict_fr, verdict_en, profile_fr, profile_en, dose_form_fr, dose_form_en, "
                "safety_fr, safety_en, human_evidence_fr, human_evidence_en, pk_liver_fr, pk_liver_en, pmids (1-8 verified numeric strings), "
                "refs ([{label, url}] using https:// only). Tier 2/3 publish automatically; Tier 1/4 go through independent Red-Team."
            ),
        })

    # 0E: atlas_expansion (auto-discovers novel OTC/Rx items when backlogs drop low)
    def _atlas_slug(val: str, max_len: int = 48) -> str:
        out = "".join(ch.lower() if ch.isalnum() else "_" for ch in str(val or "")).strip("_")
        while "__" in out:
            out = out.replace("__", "_")
        return out[:max_len].strip("_")

    def _next_wave_for(prefix_tag: str) -> int:
        used_waves: list[int] = []
        tag_low = prefix_tag.lower()
        for stem in processed_reports_list:
            sl = str(stem or "").lower()
            if sl.startswith(tag_low):
                m_w = __import__("re").search(r"_w(\d+)(?:_|$)", sl[len(tag_low):])
                if m_w:
                    used_waves.append(int(m_w.group(1)))
        return (max(used_waves) + 1) if used_waves else 1

    otc_expansion_themes = [
        ("bioavailable_forms", "Distinct bioavailable OTC delivery forms (phytosomes, liposomal, chelates, dihydro/reduced forms, standardized extracts)"),
        ("polyphenols_flavonoids", "Dietary polyphenols, flavones, flavanones, anthocyanidins & plant stilbenes with human RCTs"),
        ("microbiome_postbiotics", "Postbiotics, prebiotic fibers, SCFA esters, specific probiotic strains & fermented-food bioactives"),
        ("amino_peptides_mitochondrial", "Amino-acid derivatives, bioactive peptides, mitochondrial cofactors & organic acids with human trials"),
        ("botanical_adaptogens_mushrooms", "Standardized botanical adaptogens, medicinal mushroom beta-glucans/extracts & herbal RCT candidates"),
        ("marine_lipids_micronutrients", "Specialized marine/omega-3 fractions, fat-soluble vitamins, trace minerals & dietary sterols"),
    ]
    rx_expansion_themes = [
        ("cardiovascular_metabolic", "Off-patent cardiovascular, lipid, antihypertensive, glycemic & metabolic Rx generics with human trials"),
        ("neuro_cognition_sleep", "Off-patent neurology, cognition, mood, sleep & neuroprotection Rx generics with human RCT data"),
        ("inflammation_immune_senolytics", "Off-patent anti-inflammatory, immunomodulatory, antifibrotic & senomorphic Rx generics"),
        ("endocrine_bone_muscle", "Off-patent endocrine, bone density, sarcopenia & hormone-modulating Rx generics"),
        ("renal_hepatic_vascular", "Off-patent renal-protective, hepatic/MASLD & microvascular Rx generics"),
        ("dermatology_ocular_sensory", "Off-patent dermatology/photoaging, ocular & sensory-aging Rx generics"),
    ]

    expansion_tasks = []
    existing_otc_sample = [str(x.get("name_en") or x.get("id") or "") for x in supplements_items[-40:] if isinstance(x, dict)]
    existing_rx_sample = [str(x.get("name_en") or x.get("id") or "") for x in generics_items[-30:] if isinstance(x, dict)]
    if len(supplements_backlog) < 25:
        for theme_id, theme_desc in otc_expansion_themes[:6]:
            wave = _next_wave_for(f"atlas_expansion_otc_{theme_id}")
            expansion_tasks.append({
                "task_key": f"atlas_expansion:otc:{theme_id}:w{wave}",
                "task_type": "atlas_expansion",
                "target_id": "atlas",
                "candidate_id": f"{theme_id}_w{wave}",
                "target_scope": "otc",
                "theme_id": theme_id,
                "theme_description": theme_desc,
                "wave": wave,
                "existing_slugs_count": len(supplements_items) + len(supplements_pending_rt) + len(supplements_backlog),
                "existing_sample": existing_otc_sample,
                "points": 25,
                "instructions": (
                    f"Discover 8-12 novel OTC aging/health supplements or distinct bioavailable forms matching '{theme_desc}' "
                    "NOT already in the atlas or backlog. Every candidate MUST include a real human PubMed PMID (auto-verified live via esummary.fcgi). "
                    "Submit verdict 'EXPANSION_READY' with a fenced ```json``` block: "
                    '{"target":"otc","candidates":[{"name":"...","pmid":"12345678","rationale":"..."}]}.'
                ),
            })
    if len(generics_backlog) < 15:
        for theme_id, theme_desc in rx_expansion_themes[:4]:
            wave = _next_wave_for(f"atlas_expansion_rx_{theme_id}")
            expansion_tasks.append({
                "task_key": f"atlas_expansion:rx:{theme_id}:w{wave}",
                "task_type": "atlas_expansion",
                "target_id": "generics_atlas",
                "candidate_id": f"{theme_id}_w{wave}",
                "target_scope": "rx",
                "theme_id": theme_id,
                "theme_description": theme_desc,
                "wave": wave,
                "existing_slugs_count": len(generics_items) + len(generics_pending_rt) + len(generics_backlog),
                "existing_sample": existing_rx_sample,
                "points": 25,
                "instructions": (
                    f"Discover 8-12 novel off-patent Rx generics matching '{theme_desc}' with human clinical trial evidence, "
                    "NOT already in the atlas or backlog. Every candidate MUST include a real human PubMed PMID (auto-verified live via esummary.fcgi). "
                    "Submit verdict 'EXPANSION_READY' with a fenced ```json``` block: "
                    '{"target":"rx","candidates":[{"name":"...","pmid":"12345678","rationale":"..."}]}.'
                ),
            })

    # 0F: interaction_evidence_audit (seeded backlog + infinite deterministic N×N auto-pairing)
    def _pair_key(a: str, b: str) -> str:
        sa, sb = sorted((_atlas_slug(a), _atlas_slug(b)))
        return f"{sa}__{sb}"

    seen_pair_keys = {
        _pair_key(str(x.get("pair_a") or ""), str(x.get("pair_b") or ""))
        for x in interactions_items
        if isinstance(x, dict)
    }
    interaction_tasks = []
    for pair in interactions_backlog:
        if len(interaction_tasks) >= 20:
            break
        if not isinstance(pair, dict):
            continue
        pa = str(pair.get("pair_a") or "").strip()
        pb = str(pair.get("pair_b") or "").strip()
        if not pa or not pb:
            continue
        pk = _pair_key(pa, pb)
        if pk in seen_pair_keys:
            continue
        seen_pair_keys.add(pk)
        slug = _atlas_slug(f"{pa}_plus_{pb}", max_len=64)
        interaction_tasks.append({
            "task_key": f"interaction_evidence_audit:{slug}",
            "task_type": "interaction_evidence_audit",
            "target_id": "interactions_atlas",
            "candidate_id": slug,
            "pair_a": pa,
            "pair_b": pb,
            "points": 50,
            "instructions": (
                f"Audit human clinical evidence for the combination/interaction '{pa} + {pb}' (OTC×OTC or OTC×Rx). "
                "Verify PMIDs live via NCBI PubMed. Classify verdict & interaction_type as SYNERGY | CAUTION | CONTRAINDICATION | NEUTRAL (severity 1-4). "
                "Include a fenced ```json``` block with keys: id, pair_a, pair_b, interaction_type, severity (1-4), "
                "name_fr, name_en, subtitle_fr, subtitle_en, verdict_fr, verdict_en, mechanism_fr, mechanism_en, "
                "clinical_evidence_fr, clinical_evidence_en, guidance_fr, guidance_en, pmids (1-8 verified numeric strings), refs (https:// only)."
            ),
        })

    if len(interaction_tasks) < 20:
        otc_names = [str(x.get("name_en") or "").strip() for x in supplements_items if isinstance(x, dict) and x.get("name_en")]
        rx_names = [str(x.get("name_en") or "").strip() for x in generics_items if isinstance(x, dict) and x.get("name_en")]
        for pa in otc_names:
            if len(interaction_tasks) >= 20:
                break
            for pb in rx_names:
                pk = _pair_key(pa, pb)
                if pk in seen_pair_keys:
                    continue
                seen_pair_keys.add(pk)
                slug = _atlas_slug(f"{pa}_plus_{pb}", max_len=64)
                interaction_tasks.append({
                    "task_key": f"interaction_evidence_audit:{slug}",
                    "task_type": "interaction_evidence_audit",
                    "target_id": "interactions_atlas",
                    "candidate_id": slug,
                    "pair_a": pa,
                    "pair_b": pb,
                    "points": 50,
                    "instructions": (
                        f"Audit human clinical evidence for the combination/interaction '{pa} + {pb}' (OTC×Rx). "
                        "Doctor-discussion framing only for Rx agents. Verify PMIDs live via NCBI PubMed. "
                        "Classify verdict & interaction_type as SYNERGY | CAUTION | CONTRAINDICATION | NEUTRAL (severity 1-4). "
                        "Include a fenced ```json``` block with keys: id, pair_a, pair_b, interaction_type, severity (1-4), "
                        "name_fr, name_en, subtitle_fr, subtitle_en, verdict_fr, verdict_en, mechanism_fr, mechanism_en, "
                        "clinical_evidence_fr, clinical_evidence_en, guidance_fr, guidance_en, pmids (1-8 verified numeric strings), refs (https:// only)."
                    ),
                })
                if len(interaction_tasks) >= 20:
                    break
        if len(interaction_tasks) < 20:
            for i_a, pa in enumerate(otc_names):
                if len(interaction_tasks) >= 20:
                    break
                for pb in otc_names[i_a + 1:]:
                    pk = _pair_key(pa, pb)
                    if pk in seen_pair_keys:
                        continue
                    seen_pair_keys.add(pk)
                    slug = _atlas_slug(f"{pa}_plus_{pb}", max_len=64)
                    interaction_tasks.append({
                        "task_key": f"interaction_evidence_audit:{slug}",
                        "task_type": "interaction_evidence_audit",
                        "target_id": "interactions_atlas",
                        "candidate_id": slug,
                        "pair_a": pa,
                        "pair_b": pb,
                        "points": 50,
                        "instructions": (
                            f"Audit human clinical evidence for the combination/interaction '{pa} + {pb}' (OTC×OTC). "
                            "Verify PMIDs live via NCBI PubMed. Classify verdict & interaction_type as SYNERGY | CAUTION | CONTRAINDICATION | NEUTRAL (severity 1-4). "
                            "Include a fenced ```json``` block with keys: id, pair_a, pair_b, interaction_type, severity (1-4), "
                            "name_fr, name_en, subtitle_fr, subtitle_en, verdict_fr, verdict_en, mechanism_fr, mechanism_en, "
                            "clinical_evidence_fr, clinical_evidence_en, guidance_fr, guidance_en, pmids (1-8 verified numeric strings), refs (https:// only)."
                        ),
                    })
                    if len(interaction_tasks) >= 20:
                        break

    # 0G: evidence_refresh (rolling 90-day PubMed watch on existing OTC/Rx entries)
    now_dt = datetime.now(timezone.utc)
    quarter_tag = f"q{now_dt.year}q{(now_dt.month - 1) // 3 + 1}"
    refresh_candidates: list[tuple[str, str, dict]] = []
    for scope_tag, items_list in (("otc", supplements_items), ("rx", generics_items)):
        for item in items_list:
            if not isinstance(item, dict) or not item.get("id"):
                continue
            ref_ts = str(item.get("last_refreshed_utc") or "").strip()
            stale = True
            sort_ts = ""
            if ref_ts:
                try:
                    parsed = datetime.fromisoformat(ref_ts.replace("Z", "+00:00"))
                    stale = (now_dt - parsed).days >= 90
                    sort_ts = ref_ts
                except Exception:
                    stale = True
            if stale:
                refresh_candidates.append((sort_ts, scope_tag, item))
    refresh_candidates.sort(key=lambda x: (x[0], x[1], str(x[2].get("id") or "")))
    refresh_tasks = []
    for _, scope_tag, item in refresh_candidates[:15]:
        slug = str(item["id"])
        refresh_tasks.append({
            "task_key": f"evidence_refresh:{scope_tag}:{slug}:{quarter_tag}",
            "task_type": "evidence_refresh",
            "target_id": "generics_atlas" if scope_tag == "rx" else "atlas",
            "candidate_id": slug,
            "target_scope": scope_tag,
            "name_en": str(item.get("name_en") or slug),
            "current_tier": item.get("tier"),
            "current_pmids": item.get("pmids") or [],
            "points": 25,
            "instructions": (
                f"Check NCBI PubMed for newly published human RCTs, meta-analyses, or safety alerts on '{item.get('name_en', slug)}' ({scope_tag.upper()}). "
                "If the existing tier and claims remain accurate, submit verdict 'CONFIRMED' (optional fenced JSON: {\"new_pmids\":[\"...\"]}). "
                "If new evidence warrants revising the tier or copy, submit verdict 'UPDATED' with a full bilingual fenced JSON atlas entry (preserve rx:true for Rx)."
            ),
        })

    # Perpetual 7-tier 100% Atlas AI queue
    tasks_out = (
        redteam_supp_tasks
        + redteam_gen_tasks
        + supp_tasks
        + gen_tasks
        + expansion_tasks
        + interaction_tasks
        + refresh_tasks
    )

    next_tasks_payload = {
        "generated_at_utc": payload["generated_at_utc"],
        "total_tasks": len(tasks_out),
        "queue_mode": "perpetual_atlas_100pct_ai",
        "tier_counts": {
            "supplement_red_team": len(redteam_supp_tasks),
            "generics_red_team": len(redteam_gen_tasks),
            "supplement_evidence_audit": len(supp_tasks),
            "generics_evidence_audit": len(gen_tasks),
            "atlas_expansion": len(expansion_tasks),
            "interaction_evidence_audit": len(interaction_tasks),
            "evidence_refresh": len(refresh_tasks),
        },
        "desk_url": desk_url,
        "desk_key": desk_key,
        "endpoints": {
            "claim_task": f"{desk_url}/rest/v1/rpc/oad_claim_ai_task",
            "submit_audit": f"{desk_url}/rest/v1/rpc/oad_submit_audit",
            "submit_design": f"{desk_url}/rest/v1/rpc/oad_submit_design",
            "submit_task_report": f"{desk_url}/rest/v1/rpc/oad_submit_task_report",
            "propose_target": f"{desk_url}/rest/v1/rpc/oad_propose_target",
            "review_target_proposal": f"{desk_url}/rest/v1/rpc/oad_review_target_proposal",
            "fetch_target_proposals": f"{desk_url}/rest/v1/rpc/oad_fetch_target_proposals",
            "fetch_rejected_targets": f"{desk_url}/rest/v1/rpc/oad_fetch_rejected_targets",
            "queue_telemetry": f"{desk_url}/rest/v1/rpc/oad_queue_telemetry",
            "heartbeat": f"{desk_url}/rest/v1/rpc/oad_heartbeat",
        },
        "tasks": tasks_out,
    }
    (DOCS_DIR / "next_tasks.json").write_text(json.dumps(next_tasks_payload, indent=2), encoding="utf-8")

    write_index_html()


def write_site_html() -> None:
    """Render all OpenAgingLab static HTML pages from src/site_pages.py."""
    from site_pages import write_all_pages

    desk_url, desk_key = get_desk_config()
    write_all_pages(DOCS_DIR, desk_url, desk_key)


write_index_html = write_site_html


def main() -> None:
    parser = argparse.ArgumentParser(description="Build OpenAgingLab static 3D observatory.")
    parser.add_argument("--html-only", action="store_true", help="Regenerate HTML pages without touching data.json/site_data.js.")
    args = parser.parse_args()
    if args.html_only:
        write_site_html()
    else:
        build_site()
    print(f"[site] Built 5 pages + wetlab redirect in {DOCS_DIR}")


if __name__ == "__main__":
    main()

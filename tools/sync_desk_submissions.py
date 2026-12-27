"""Fetch anonymous Desk submissions, GPU MD runs, and AI audits, verify, and merge into the repo."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests
from rdkit import Chem

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from autobalance import compute_autobalance_plan
from build_site import build_site
from desk_client import (
    fetch_pending_audits,
    fetch_pending_designs,
    fetch_pending_gpu_md,
    fetch_pending_submissions,
    fetch_pending_task_reports,
    fetch_queue_telemetry,
    fetch_rejected_targets,
    fetch_target_proposals,
    get_desk_config,
)
from dock_core import ORGANIC_ELEMENTS, standardize_and_profile
from enrich_finalists import enrich_finalists
from ingest_supplements import ingest_supplement_reports
from prepare_library import _NON_EDIBLE_DYE_RE
from verify_candidate import is_clinical_repurposing_phase, verify_candidate

SUBMISSIONS_DIR = ROOT_DIR / "submissions"
POSES_DIR = ROOT_DIR / "docs" / "poses"
STATE_DIR = ROOT_DIR / "state"
DOSSIERS_DIR = ROOT_DIR / "dossiers"
SHARDS_DIR = ROOT_DIR / "data" / "shards"
OTC_COMMUNITY_SHARD = SHARDS_DIR / "shard_000_otc_community.tsv"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"
AUDITED_PATH = STATE_DIR / "audited.json"


def _mark_ci_verified(submission_id: str) -> None:
    """Optionally mark a submission verified in Supabase and clear bulky PDBQT text."""
    _patch_desk_table("oad_submissions", "submission_id", submission_id, {"ci_verified": True, "pose_pdbqt": ""})


def _mark_ci_rejected(submission_id: str, reason: str) -> None:
    """Mark a CI-rejected Desk submission so it stops blocking the pending queue."""
    if not submission_id:
        return
    _patch_desk_table(
        "oad_submissions",
        "submission_id",
        submission_id,
        {"ci_verified": True, "verdict": (reason or "CI_REJECTED")[:64], "pose_pdbqt": ""},
    )


def _verify_single_desk_row(task: tuple[dict, int, int]) -> dict:
    """Worker-safe deterministic verification of a single pending Desk candidate."""
    row, exhaustiveness, timeout_s = task
    sub_id = str(row.get("submission_id") or "").strip()
    target_id = str(row.get("target_id") or "").strip()
    mol_id = str(row.get("mol_id") or "").strip()
    smiles = str(row.get("smiles") or "").strip()
    if not sub_id or not target_id or not smiles:
        return {"ok": False, "sub_id": sub_id}

    pose_path = POSES_DIR / f"{sub_id}.pdbqt"
    res = verify_candidate(
        target_id=target_id,
        smiles=smiles,
        name=str(row.get("name") or sub_id),
        source_id=mol_id,
        exhaustiveness=exhaustiveness,
        save_pose=pose_path,
        timeout_s=timeout_s,
        clinical_phase=str(row.get("clinical_phase") or ""),
    )
    if res.get("verdict") != "PASS_PEARL":
        if pose_path.exists():
            pose_path.unlink(missing_ok=True)
        return {"ok": False, "sub_id": sub_id, "verdict": res.get("verdict")}

    claimed = row.get("consensus_kcal")
    recomputed = float(res["consensus_kcal"])
    if claimed is not None and abs(recomputed - float(claimed)) > 0.75:
        if pose_path.exists():
            pose_path.unlink(missing_ok=True)
        return {"ok": False, "sub_id": sub_id, "verdict": "FAIL_DELTA_MISMATCH"}

    confs = res.get("conformations", [])
    prof = res.get("profile") or {}
    payload = {
        "submission_id": sub_id,
        "target_id": target_id,
        "mol_id": mol_id,
        "name": row.get("name") or sub_id,
        "smiles": smiles,
        "source": row.get("source") or "Desk",
        "clinical_phase": row.get("clinical_phase") or "-",
        "node_name": row.get("node_name") or "community-node",
        "verdict": res["verdict"],
        "consensus_kcal": recomputed,
        "conf1_kcal": confs[0]["affinity_kcal"] if len(confs) >= 1 else None,
        "conf2_kcal": confs[1]["affinity_kcal"] if len(confs) >= 2 else None,
        "max_tanimoto": res.get("max_tanimoto"),
        "qed": prof.get("qed", row.get("qed")),
        "n_pocket_contacts": res.get("min_pocket_contacts"),
        "n_polar_contacts": res.get("min_polar_contacts"),
        "contacted_residues": ", ".join((res.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10]),
        "pose_pdbqt": pose_path.read_text(encoding="utf-8", errors="replace") if pose_path.exists() else "",
        "created_at_utc": row.get("created_at") or datetime.now(timezone.utc).isoformat(),
    }
    if res.get("known_primary_target") is not None:
        payload["known_primary_target"] = res["known_primary_target"]
    return {"ok": True, "sub_id": sub_id, "payload": payload}


def _merge_pending_gpu_md(known_ids: set[str]) -> int:
    """Merge anonymous Desk GPU MD validations into state/gpu_md_results.json."""
    existing: dict[str, dict] = {}
    if GPU_MD_PATH.exists():
        try:
            existing = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    already_stage4 = [
        gid for gid, v in existing.items()
        if int(v.get("replicates") or 1) >= 3
        and (int(v.get("replicates") or 1) * float(v.get("duration_ps") or 0.0)) >= 6000.0
    ]
    rows = fetch_pending_gpu_md(limit=200, exclude_ids=already_stage4)
    if not rows:
        return 0

    merged_count = 0
    for r in rows:
        gid = str(r.get("id") or "").strip()
        if not gid or gid not in known_ids:
            continue
        verdict = str(r.get("verdict") or "")
        if verdict not in (
            "STABLE_BINDER",
            "MARGINAL_BINDER",
            "UNSTABLE_EJECTED",
            "STABLE_EXPLICIT",
            "MARGINAL_EXPLICIT",
            "UNSTABLE_EXPLICIT",
        ):
            continue
        rep_new = int(r.get("replicates") or 1)
        dur_new = float(r.get("duration_ps") or 50.0)
        budget_new = rep_new * dur_new
        cur = existing.get(gid)
        if cur:
            budget_cur = int(cur.get("replicates") or 1) * float(cur.get("duration_ps") or 0.0)
            if budget_new <= budget_cur:
                _patch_desk_table("oad_gpu_md", "id", gid, {"merged": True})
                continue
        existing[gid] = {
            k: v for k, v in r.items() if k not in ("merged",) and v is not None
        }
        _patch_desk_table("oad_gpu_md", "id", gid, {"merged": True})
        merged_count += 1

    if merged_count > 0:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        GPU_MD_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    return merged_count


_AUDIT_EVIDENCE_RE = re.compile(
    r"(CHEMBL\d+|PMID|PubMed|10\.\d{4,9}/|\b\d+(?:\.\d+)?\s*(?:nM|µM|uM|kcal/mol)\b|IC50|EC50|\bKi\b|\bKd\b|UniProt)",
    re.IGNORECASE,
)


def _load_known_pearl_ids() -> set[str]:
    """Collect every verified pearl ID across submissions/ and docs/data.json."""
    ids = {p.stem for p in SUBMISSIONS_DIR.glob("*.json")}
    data_path = ROOT_DIR / "docs" / "data.json"
    if data_path.exists():
        try:
            payload = json.loads(data_path.read_text(encoding="utf-8"))
            for t in payload.get("targets", []):
                for p in t.get("pearls", []):
                    pid = str(p.get("id") or "").strip()
                    if pid:
                        ids.add(pid)
        except Exception:
            pass
    return ids


def _merge_pending_audits(known_ids: set[str]) -> int:
    """Merge anonymous Desk AI audits into dossiers/ and state/audited.json."""
    existing: dict[str, dict] = {}
    if AUDITED_PATH.exists():
        try:
            existing = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    rows = fetch_pending_audits(limit=500, exclude_ids=list(existing.keys()))
    if not rows:
        return 0

    DOSSIERS_DIR.mkdir(parents=True, exist_ok=True)
    merged_count = 0
    per_node_counts: dict[str, int] = {}
    for r in rows:
        aid = str(r.get("id") or "").strip()
        verdict = str(r.get("verdict") or "").strip()
        reason = str(r.get("one_line_reason") or "").strip()
        dossier_md = str(r.get("dossier_md") or "")
        node_name = str(r.get("node_name") or "agent-node").strip() or "agent-node"
        if (
            not aid
            or aid not in known_ids
            or aid in existing
            or verdict not in ("PROMISING_NOVEL", "UNCERTAIN_NEEDS_DATA", "REJECTED_CLINICAL_SAFETY")
            or len(reason) < 10
            or len(dossier_md) < 200
            or not _AUDIT_EVIDENCE_RE.search(dossier_md)
        ):
            continue
        if per_node_counts.get(node_name, 0) >= 500:
            continue
        per_node_counts[node_name] = per_node_counts.get(node_name, 0) + 1
        dossier_rel = f"dossiers/{aid}.md"
        (ROOT_DIR / dossier_rel).write_text(dossier_md, encoding="utf-8")
        entry = {
            "verdict": verdict,
            "one_line_reason": reason[:400],
            "dossier_path": dossier_rel,
            "audited_at_utc": str(r.get("audited_at_utc") or datetime.now(timezone.utc).isoformat()),
            "audited_by": node_name,
        }
        if r.get("agent_tool"):
            entry["agent_tool"] = str(r["agent_tool"])[:48]
        if r.get("model"):
            entry["model"] = str(r["model"])[:64]
        existing[aid] = entry
        _patch_desk_table("oad_audits", "id", aid, {"merged": True})
        merged_count += 1

    if merged_count > 0:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        AUDITED_PATH.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    return merged_count


def _patch_desk_table(table: str, key_col: str, key_val: str, patch_body: dict) -> bool:
    """Optionally update Desk table status when OAD_SUPABASE_SERVICE_KEY is available."""
    service_key = os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()
    if not service_key:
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
            f"{url}/rest/v1/{table}",
            params={key_col: f"eq.{key_val}"},
            headers=headers,
            json=patch_body,
            timeout=8,
        )
        if 200 <= resp.status_code < 300:
            return True
        print(
            f"[desk_patch] {table} {key_col}={key_val} failed HTTP {resp.status_code}: {resp.text[:200]}",
            file=sys.stderr,
        )
        return False
    except Exception as exc:
        print(f"[desk_patch] {table} {key_col}={key_val} error: {exc}", file=sys.stderr)
        return False


def _verify_single_ai_design(task: tuple[dict, int, int]) -> dict:
    """Deterministically verify one pending de novo AI design from oad_ai_designs."""
    row, exhaustiveness, timeout_s = task
    did = str(row.get("design_id") or "").strip()
    tid = str(row.get("target_id") or "").strip()
    smi = str(row.get("smiles") or "").strip()
    name = str(row.get("name") or did).strip()
    if not did or not tid or not smi:
        return {"ok": False, "design_id": did, "verdict": "INVALID"}

    sub_id = f"{tid}_{did}"
    pose_path = POSES_DIR / f"{sub_id}.pdbqt"
    try:
        res = verify_candidate(
            target_id=tid,
            smiles=smi,
            name=name,
            source_id=did,
            exhaustiveness=exhaustiveness,
            save_pose=pose_path,
            timeout_s=timeout_s,
        )
    except Exception as exc:
        return {"ok": False, "design_id": did, "verdict": f"ERR:{exc}"}

    verdict = str(res.get("verdict") or "FAIL")
    if verdict != "PASS_PEARL":
        if pose_path.exists():
            pose_path.unlink(missing_ok=True)
        return {"ok": False, "design_id": did, "verdict": verdict, "consensus_kcal": res.get("consensus_kcal")}

    _, prof_fast = standardize_and_profile(smi, skip_heavy_checks=True)
    confs = res.get("conformations", [])
    prof = res.get("profile") or prof_fast or {}
    payload = {
        "submission_id": sub_id,
        "target_id": tid,
        "mol_id": did,
        "name": name,
        "smiles": smi,
        "source": "AI-Design",
        "clinical_phase": "AI Design",
        "node_name": row.get("node_name") or "agent-node",
        "verdict": verdict,
        "consensus_kcal": res.get("consensus_kcal"),
        "conf1_kcal": confs[0]["affinity_kcal"] if len(confs) >= 1 else None,
        "conf2_kcal": confs[1]["affinity_kcal"] if len(confs) >= 2 else None,
        "max_tanimoto": res.get("max_tanimoto"),
        "qed": prof.get("qed"),
        "n_pocket_contacts": res.get("min_pocket_contacts"),
        "n_polar_contacts": res.get("min_polar_contacts"),
        "contacted_residues": ", ".join((res.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10]),
        "pose_pdbqt": pose_path.read_text(encoding="utf-8", errors="replace") if pose_path.exists() else "",
        "created_at_utc": row.get("created_at") or datetime.now(timezone.utc).isoformat(),
    }
    return {"ok": True, "design_id": did, "sub_id": sub_id, "payload": payload, "consensus_kcal": res.get("consensus_kcal")}


def _verify_pending_ai_designs(existing_sub_ids: list[str], exhaustiveness: int, timeout_s: int, workers: int) -> int:
    """Verify pending AI-proposed de novo SMILES and promote PASS_PEARL hits into submissions/."""
    existing_design_ids = []
    for sid in existing_sub_ids:
        if "_AI_DES_" in sid:
            existing_design_ids.append("AI_DES_" + sid.split("_AI_DES_", 1)[1])
    pending = fetch_pending_designs(limit=20, exclude_ids=existing_design_ids)
    if not pending:
        return 0

    accepted = 0
    tasks = [(row, exhaustiveness, timeout_s) for row in pending]
    with ProcessPoolExecutor(max_workers=max(1, workers)) as pool:
        for fut in as_completed([pool.submit(_verify_single_ai_design, t) for t in tasks]):
            res = fut.result()
            did = res["design_id"]
            if res.get("ok"):
                sub_id = res["sub_id"]
                out_path = SUBMISSIONS_DIR / f"{sub_id}.json"
                out_path.write_text(json.dumps(res["payload"], indent=2), encoding="utf-8")
                _patch_desk_table(
                    "oad_ai_designs",
                    "design_id",
                    did,
                    {"ci_status": "PASS_PEARL", "consensus_kcal": res.get("consensus_kcal")},
                )
                accepted += 1
            else:
                _patch_desk_table(
                    "oad_ai_designs",
                    "design_id",
                    did,
                    {"ci_status": str(res.get("verdict") or "REJECTED")[:48], "consensus_kcal": res.get("consensus_kcal")},
                )
    return accepted


def _merge_pending_task_reports() -> int:
    """Save unmerged red-team audit and target-unblock AI reports into dossiers/reports/."""
    reports_dir = DOSSIERS_DIR / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    existing_ids = [p.stem for p in reports_dir.glob("*.md")]
    rows = fetch_pending_task_reports(limit=250, exclude_ids=existing_ids)
    if not rows:
        return 0

    merged = 0
    for r in rows:
        rid = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(r.get("report_id") or "").strip())
        md = str(r.get("report_md") or "")
        summary = str(r.get("summary") or "").strip()
        if not rid or len(md) < 200 or len(summary) < 15:
            continue
        out_path = reports_dir / f"{rid}.md"
        if not out_path.exists():
            header = (
                f"<!-- task_key={r.get('task_key','')} | type={r.get('task_type','')} "
                f"| verdict={r.get('verdict','')} | by={r.get('node_name','')} ({r.get('model','')}) -->\n\n"
            )
            out_path.write_text(header + md, encoding="utf-8")
            merged += 1
        _patch_desk_table("oad_task_reports", "report_id", str(r.get("report_id") or ""), {"merged": True})
    return merged


def _strip_md_cell(val: str) -> str:
    """Remove outer backticks, bold/italic markers, and whitespace from a Markdown table cell."""
    s = str(val or "").strip()
    if s.startswith("`") and s.endswith("`") and len(s) >= 2:
        s = s[1:-1].strip()
    s = re.sub(r"^\*\*|\*\*$", "", s).strip()
    return s.replace("\t", " ").replace("\r", "").replace("\n", " ").strip()


def _parse_otc_markdown_rows(report_md: str, default_moa: str = "") -> list[dict]:
    """Extract (name, cid, smiles, moa) rows from Markdown pipe tables in an otc_expansion report."""
    parsed: list[dict] = []
    lines = str(report_md or "").splitlines()
    col_map: dict[str, int] = {}
    for raw in lines:
        line = raw.strip()
        if "|" not in line:
            col_map = {}
            continue
        cells = [_strip_md_cell(c) for c in line.strip("|").split("|")]
        if not cells:
            continue
        if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) or c == "" for c in cells):
            continue
        low = [c.lower().replace(" ", "_") for c in cells]
        if "smiles" in low and any("name" in c for c in low):
            col_map = {}
            for idx, h in enumerate(low):
                if h == "smiles" or "smiles" in h:
                    col_map.setdefault("smiles", idx)
                elif h == "name" or h.endswith("_name") or "compound" in h:
                    col_map.setdefault("name", idx)
                elif "cid" in h:
                    col_map.setdefault("cid", idx)
                elif "source" in h or "dietary" in h or "otc" in h or "moa" in h:
                    col_map.setdefault("moa", idx)
            continue
        if not col_map or "smiles" not in col_map or "name" not in col_map:
            continue
        max_req = max(col_map["smiles"], col_map["name"])
        if len(cells) <= max_req:
            continue
        name = cells[col_map["name"]]
        smiles = cells[col_map["smiles"]]
        cid = cells[col_map["cid"]] if "cid" in col_map and col_map["cid"] < len(cells) else ""
        moa = cells[col_map["moa"]] if "moa" in col_map and col_map["moa"] < len(cells) else ""
        cid_digits = re.sub(r"[^0-9]", "", cid)
        if name and smiles:
            parsed.append({
                "name": name,
                "cid": cid_digits,
                "smiles": smiles,
                "moa": (moa or default_moa)[:80],
            })
    return parsed


def _ingest_otc_expansion_reports() -> int:
    """Deterministically validate (RDKit/PAINS/MW/RotB/non-dye) and append otc_expansion compounds to shard_000_otc_community.tsv."""
    SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    seen_ik: set[str] = set()
    seen_smi: set[str] = set()
    seen_ids: set[str] = set()

    for sp in sorted(SHARDS_DIR.glob("shard_000_*.tsv")):
        try:
            with sp.open("r", encoding="utf-8", errors="replace", newline="") as fh:
                for row in csv.DictReader(fh, delimiter="\t"):
                    mid = (row.get("mol_id") or "").strip()
                    if sp == OTC_COMMUNITY_SHARD and mid:
                        seen_ids.add(mid)
                    smi = (row.get("smiles") or "").strip()
                    if not smi:
                        continue
                    mol = Chem.MolFromSmiles(smi)
                    if mol is None:
                        continue
                    seen_ik.add(Chem.MolToInchiKey(mol))
                    seen_smi.add(Chem.MolToSmiles(mol, isomericSmiles=True))
        except Exception:
            continue

    candidate_docs: list[tuple[str, str]] = []
    seen_keys: set[str] = set()

    # 1. Fetch all otc_expansion reports directly from Supabase Desk via public SECURITY DEFINER RPC
    try:
        desk_url, desk_key = get_desk_config()
        if desk_url and desk_key:
            headers = {"apikey": desk_key, "Content-Type": "application/json"}
            if desk_key.startswith("eyJ"):
                headers["Authorization"] = f"Bearer {desk_key}"
            resp = requests.post(
                f"{desk_url}/rest/v1/rpc/oad_fetch_otc_reports",
                headers=headers,
                json={"p_limit": 500},
                timeout=20,
            )
            if resp.ok and isinstance(resp.json(), list):
                for r in resp.json():
                    rk = str(r.get("report_id") or r.get("task_key") or "")
                    tk = str(r.get("task_key") or "")
                    md = str(r.get("report_md") or "")
                    if md and rk not in seen_keys:
                        seen_keys.add(rk)
                        candidate_docs.append((tk, md))
    except Exception as exc:
        print(f"[otc_ingest] Desk fetch skipped: {exc}", file=sys.stderr)

    # 2. Also include any local otc_expansion report files in dossiers/reports/
    reports_dir = DOSSIERS_DIR / "reports"
    if reports_dir.exists():
        for rp in sorted(reports_dir.glob("*otc_expansion*.md")):
            rk = rp.stem
            if rk in seen_keys:
                continue
            seen_keys.add(rk)
            candidate_docs.append((rk, rp.read_text(encoding="utf-8", errors="replace")))

    if not candidate_docs:
        return 0

    new_rows: list[list[str]] = []
    for task_key, md in candidate_docs:
        parts = task_key.split(":")
        theme_hint = parts[1] if len(parts) >= 2 else task_key
        for item in _parse_otc_markdown_rows(md, default_moa=theme_hint):
            name = item["name"]
            if _NON_EDIBLE_DYE_RE.search(name):
                continue
            mol, prof = standardize_and_profile(item["smiles"])
            if mol is None or prof.get("error"):
                continue
            elems = {a.GetSymbol() for a in mol.GetAtoms()}
            if not elems.issubset(ORGANIC_ELEMENTS):
                continue
            if int(prof.get("pains_count") or 0) > 0:
                continue
            if not (180.0 <= float(prof["mw"]) <= 560.0 and int(prof["rotb"]) <= 9):
                continue
            ik = prof["inchi_key"]
            csmi = prof["canonical_smiles"]
            if ik in seen_ik or csmi in seen_smi:
                continue

            cid = item["cid"]
            mol_id = f"OTCC_{cid}" if cid and f"OTCC_{cid}" not in seen_ids else f"OTCC_{ik[:10]}"
            if mol_id in seen_ids:
                continue

            seen_ik.add(ik)
            seen_smi.add(csmi)
            seen_ids.add(mol_id)
            new_rows.append([
                mol_id,
                name[:120],
                csmi,
                "OTC-Community",
                "OTC/Nutra",
                (item["moa"] or theme_hint or "Community OTC")[:80],
                str(prof["mw"]),
                str(prof["clogp"]),
                str(prof["qed"]),
                str(prof["rotb"]),
            ])

    if not new_rows:
        return 0

    write_header = not OTC_COMMUNITY_SHARD.exists() or OTC_COMMUNITY_SHARD.stat().st_size == 0
    with OTC_COMMUNITY_SHARD.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        if write_header:
            w.writerow(["mol_id", "name", "smiles", "source", "clinical_phase", "moa", "mw", "clogp", "qed", "rotb"])
        w.writerows(new_rows)

    return len(new_rows)


def _load_next_tasks_projection() -> tuple:
    """Snapshot structural autobalance signature of docs/next_tasks.json to skip timestamp-only builds."""
    nt_path = ROOT_DIR / "docs" / "next_tasks.json"
    if not nt_path.exists():
        return ()
    try:
        nt = json.loads(nt_path.read_text(encoding="utf-8"))
        ab = nt.get("autobalance") or {}
        bp = ab.get("backpressure") or {}
        res = ab.get("reserve") or {}
        peer_ids = sorted(
            str(t.get("proposal_id") or "")
            for t in nt.get("tasks", [])
            if t.get("task_type") == "target_peer_review"
        )
        return (
            ab.get("regime"),
            ab.get("quotas"),
            tuple(sorted(bp.get("saturated_design_targets") or [])),
            int(res.get("inflight_proposals") or 0),
            tuple(peer_ids),
        )
    except Exception:
        return ()


def _apply_autobalance_policy_updates() -> tuple[int, dict, tuple]:
    """Compute autobalance plan, apply safe oad_target_policy updates, and return projected signature."""
    telemetry = fetch_queue_telemetry(window_minutes=30) or {}
    pending_proposals = fetch_target_proposals(statuses=["pending_review", "approved_for_ci"], limit=20)
    rejected_targets = fetch_rejected_targets()

    targets_out: list[dict] = []
    data_path = ROOT_DIR / "docs" / "data.json"
    if data_path.exists():
        try:
            targets_out = json.loads(data_path.read_text(encoding="utf-8")).get("targets", [])
        except Exception:
            targets_out = []

    audited_map: dict = {}
    if AUDITED_PATH.exists():
        try:
            audited_map = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        except Exception:
            audited_map = {}

    gpu_md_map: dict = {}
    if GPU_MD_PATH.exists():
        try:
            gpu_md_map = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            gpu_md_map = {}

    plan = compute_autobalance_plan(
        telemetry=telemetry,
        targets_out=targets_out,
        pending_proposals=pending_proposals,
        rejected_targets=rejected_targets,
        audited_map=audited_map,
        gpu_md_map=gpu_md_map,
        repurposing_only=True,
    )

    policy_updated = 0
    if os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip():
        for rec in plan.get("policy_recommendations") or []:
            tid = str(rec.get("target_id") or "")
            patch = rec.get("patch") or {}
            if tid and patch and _patch_desk_table("oad_target_policy", "target_id", tid, patch):
                policy_updated += 1
                print(f"[autobalance] policy updated for {tid}: {patch} ({rec.get('reason','')})")

    peer_ids = sorted(
        str(p.get("proposal_id") or "")
        for p in pending_proposals
        if (p.get("status") or "pending_review") == "pending_review"
    )
    bp = plan.get("backpressure") or {}
    res = plan.get("reserve") or {}
    projected_sig = (
        plan.get("regime"),
        plan.get("quotas"),
        tuple(sorted(bp.get("saturated_design_targets") or [])),
        int(res.get("inflight_proposals") or 0),
        tuple(peer_ids),
    )
    return policy_updated, plan, projected_sig


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify pending Supabase Desk submissions deterministically.")
    parser.add_argument("--target", default="", help="Optional target_id filter for pending submissions.")
    parser.add_argument("--limit", type=int, default=40)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--dry-run", action="store_true", help="List pending items without verifying or writing files.")
    parser.add_argument("--force-build", action="store_true", help="Rebuild docs even if no new Desk rows were merged.")
    parser.add_argument("--include-catalog", action="store_true", help="Also verify non-clinical catalog submissions and AI designs.")
    args = parser.parse_args()

    SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    existing_ids = [p.stem for p in SUBMISSIONS_DIR.glob("*.json")]
    target_filter = args.target.strip().lower()
    _phase_rank = {
        "otc/nutra": 0,
        "otc": 0,
        "nutraceutical": 0,
        "gras": 0,
        "launched": 1,
        "approved": 1,
        "phase 4": 1,
        "phase 3": 2,
        "phase 2/phase 3": 2,
        "phase 2": 3,
        "phase 1/phase 2": 3,
        "phase 1": 4,
        "early phase 1": 4,
    }
    pending: list[dict] = []
    exclude_ids = list(existing_ids)
    seen_sub_ids: set[str] = set(existing_ids)
    max_pages = 6 if (target_filter or not args.include_catalog) else 1
    page_lim = 250 if (target_filter or not args.include_catalog) else args.limit
    for _ in range(max_pages):
        batch = fetch_pending_submissions(limit=page_lim, exclude_ids=exclude_ids)
        if not batch:
            break
        added_raw = 0
        for r in batch:
            sid = str(r.get("submission_id") or "").strip()
            if not sid or sid in seen_sub_ids:
                continue
            seen_sub_ids.add(sid)
            exclude_ids.append(sid)
            added_raw += 1
            if not args.include_catalog and not is_clinical_repurposing_phase(r.get("clinical_phase")):
                continue
            if target_filter and str(r.get("target_id") or "").strip().lower() != target_filter:
                continue
            pending.append(r)
        if len(pending) >= args.limit or added_raw == 0:
            break
    if not args.include_catalog:
        pending.sort(key=lambda r: (_phase_rank.get(str(r.get("clinical_phase") or "").strip().lower(), 9), str(r.get("created_at") or "")))
    pending = pending[: args.limit]

    if args.dry_run:
        pending_gpu = fetch_pending_gpu_md(limit=50, exclude_ids=[])
        existing_aud = list(json.loads(AUDITED_PATH.read_text(encoding="utf-8")).keys()) if AUDITED_PATH.exists() else []
        pending_aud = fetch_pending_audits(limit=20, exclude_ids=existing_aud)
        summary = {
            "dry_run": True,
            "existing_local": len(existing_ids),
            "pending_submissions": len(pending),
            "pending_gpu_md": len(pending_gpu),
            "pending_audits": len(pending_aud),
        }
        print(json.dumps(summary, indent=2))
        return

    old_nt_sig = _load_next_tasks_projection()

    accepted = 0
    rejected = 0
    rejected_offtarget = 0
    rejected_details: list[dict] = []
    written_files: list[str] = []

    if pending:
        tasks = [(row, args.exhaustiveness, args.timeout) for row in pending]
        with ProcessPoolExecutor(max_workers=max(1, args.workers)) as pool:
            for fut in as_completed([pool.submit(_verify_single_desk_row, t) for t in tasks]):
                res = fut.result()
                if not res.get("ok"):
                    rejected += 1
                    verdict = str(res.get("verdict") or "CI_REJECTED")
                    sid = str(res.get("sub_id") or "")
                    if verdict == "FAIL_KNOWN_OFFTARGET":
                        rejected_offtarget += 1
                    rejected_details.append({"id": sid, "verdict": verdict})
                    _mark_ci_rejected(sid, verdict)
                    continue
                sub_id = res["sub_id"]
                out_path = SUBMISSIONS_DIR / f"{sub_id}.json"
                out_path.write_text(json.dumps(res["payload"], indent=2), encoding="utf-8")
                _mark_ci_verified(sub_id)
                accepted += 1
                written_files.append(str(out_path.relative_to(ROOT_DIR)))

    known_ids = _load_known_pearl_ids()
    designs_accepted = (
        _verify_pending_ai_designs(existing_ids, args.exhaustiveness, args.timeout, args.workers)
        if args.include_catalog
        else 0
    )
    if designs_accepted > 0:
        known_ids = _load_known_pearl_ids()
    gpu_merged = _merge_pending_gpu_md(known_ids)
    try:
        finalists_enriched = enrich_finalists(force=False, workers=args.workers)
    except Exception as exc:
        print(f"[sync] finalist enrichment skipped: {exc}", file=sys.stderr)
        finalists_enriched = 0
    audits_merged = _merge_pending_audits(known_ids)
    reports_merged = _merge_pending_task_reports()
    supp_ingest = ingest_supplement_reports(
        DOSSIERS_DIR / "reports",
        STATE_DIR / "supplements_atlas.json",
        STATE_DIR / "supplements_backlog.json",
        STATE_DIR / "supplements_pending_redteam.json",
        STATE_DIR / "supplements_processed_reports.json",
    )
    gen_ingest = ingest_supplement_reports(
        DOSSIERS_DIR / "reports",
        STATE_DIR / "generics_atlas.json",
        STATE_DIR / "generics_backlog.json",
        STATE_DIR / "generics_pending_redteam.json",
        STATE_DIR / "supplements_processed_reports.json",
        audit_types=("generics_evidence_audit", "generics_audit"),
        redteam_types=("generics_red_team",),
        is_rx=True,
    )
    otc_ingested = _ingest_otc_expansion_reports()
    policy_updated, autobalance_plan, new_nt_sig = _apply_autobalance_policy_updates()
    queue_shifted = bool(new_nt_sig and new_nt_sig != old_nt_sig)

    if (
        accepted > 0
        or designs_accepted > 0
        or gpu_merged > 0
        or finalists_enriched > 0
        or audits_merged > 0
        or reports_merged > 0
        or supp_ingest.get("changed", 0) > 0
        or gen_ingest.get("changed", 0) > 0
        or otc_ingested > 0
        or policy_updated > 0
        or queue_shifted
        or args.force_build
    ):
        build_site()

    print(
        json.dumps(
            {
                "checked": len(pending),
                "accepted": accepted,
                "designs_accepted": designs_accepted,
                "rejected": rejected,
                "rejected_offtarget": rejected_offtarget,
                "rejected_details": rejected_details,
                "gpu_md_merged": gpu_merged,
                "finalists_enriched": finalists_enriched,
                "audits_merged": audits_merged,
                "reports_merged": reports_merged,
                "supplements_ingested": supp_ingest,
                "generics_ingested": gen_ingest,
                "otc_ingested": otc_ingested,
                "policy_updated": policy_updated,
                "queue_shifted": queue_shifted,
                "autobalance_regime": autobalance_plan.get("regime"),
                "supabase_service_key_configured": bool(os.environ.get("OAD_SUPABASE_SERVICE_KEY", "").strip()),
                "written_files": written_files,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

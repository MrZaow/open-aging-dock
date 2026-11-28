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


def _load_audited_map() -> dict[str, dict]:
    """Load AI audit verdicts keyed by '<target_id>_<mol_id>'."""
    if not AUDITED_PATH.exists():
        return {}
    try:
        data = json.loads(AUDITED_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def build_site(conn: sqlite3.Connection | None = None) -> None:
    """Export docs/data.json, docs/site_data.js (zero-CORS), and docs/index.html."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    POSES_DIR.mkdir(parents=True, exist_ok=True)

    audited_map = _load_audited_map()
    dossier_count = len(list(DOSSIERS_DIR.glob("*.md"))) if DOSSIERS_DIR.exists() else 0

    prev_targets: dict[str, dict] = {}
    if conn is None and (DOCS_DIR / "data.json").exists():
        try:
            prev_payload = json.loads((DOCS_DIR / "data.json").read_text(encoding="utf-8"))
            prev_targets = {t["target_id"]: t for t in prev_payload.get("targets", [])}
        except Exception:
            prev_targets = {}

    close_conn = False
    if conn is None and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        close_conn = True

    targets_out = []
    receptors_inline = {}
    poses_inline = {}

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
                audit_info = audited_map.get(pid, {})
                pearls.append({
                    "id": pid, "mol_id": r[1], "name": r[2], "smiles": r[3], "source": r[4],
                    "phase": r[5], "consensus_kcal": r[6], "conf1_kcal": r[7], "conf2_kcal": r[8],
                    "max_tanimoto": r[9], "qed": r[10], "contacts": r[11], "polar": r[12],
                    "residues": r[13], "status": "CANDIDAT_3D",
                    "audit_verdict": audit_info.get("verdict"),
                    "audit_reason": audit_info.get("one_line_reason"),
                    "audit_dossier": audit_info.get("dossier_path"),
                })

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
                audit_info = audited_map.get(hid, {})
                hits.append({
                    "id": hid, "mol_id": r[0], "name": r[1], "smiles": r[2], "source": r[3],
                    "phase": r[4], "score_kcal": round(float(r[5]), 3),
                    "stage1_kcal": r[6], "conf1_kcal": r[7], "conf2_kcal": r[8],
                    "max_tanimoto": r[9], "qed": r[10], "contacts": r[11], "polar": r[12],
                    "residues": r[13], "status": r[14], "has_3d": hid in poses_inline,
                    "audit_verdict": audit_info.get("verdict"),
                    "audit_reason": audit_info.get("one_line_reason"),
                    "audit_dossier": audit_info.get("dossier_path"),
                })

        else:
            pt = prev_targets.get(tid, {})
            docked_cnt = int(pt.get("docked_count", 0))
            hits = list(pt.get("top_hits", []))
            for h in hits:
                audit_info = audited_map.get(h["id"], {})
                h["audit_verdict"] = audit_info.get("verdict")
                h["audit_reason"] = audit_info.get("one_line_reason")
                h["audit_dossier"] = audit_info.get("dossier_path")

        bench = {}
        b_path = t_dir / "benchmark.json"
        if b_path.exists():
            bench = json.loads(b_path.read_text(encoding="utf-8"))

        # Merge multi-machine GitHub submissions (e.g. from MacBook M1) not yet in local SQLite
        seen_ids = {p["id"] for p in pearls}
        if SUBMISSIONS_DIR.exists():
            for sp in sorted(SUBMISSIONS_DIR.glob(f"{tid}_*.json")):
                try:
                    sub = json.loads(sp.read_text(encoding="utf-8"))
                except Exception:
                    continue
                if sub.get("verdict") != "PASS_PEARL":
                    continue
                pid = sub.get("submission_id") or f"{tid}_{sub.get('mol_id', '')}"
                if pid in seen_ids:
                    continue
                seen_ids.add(pid)
                pose_text = sub.get("pose_pdbqt", "")
                if pose_text:
                    poses_inline[pid] = pose_text
                audit_info = audited_map.get(pid, {})
                src_label = sub.get("source", "")
                if sub.get("node_name"):
                    src_label = f"{src_label} · {sub['node_name']}" if src_label else sub["node_name"]
                pearls.append({
                    "id": pid, "mol_id": sub.get("mol_id", ""), "name": sub.get("name", pid),
                    "smiles": sub.get("smiles", ""), "source": src_label,
                    "phase": sub.get("clinical_phase", "-"), "consensus_kcal": sub.get("consensus_kcal"),
                    "conf1_kcal": sub.get("conf1_kcal"), "conf2_kcal": sub.get("conf2_kcal"),
                    "max_tanimoto": sub.get("max_tanimoto"), "qed": sub.get("qed"),
                    "contacts": sub.get("n_pocket_contacts"), "polar": sub.get("n_polar_contacts"),
                    "residues": sub.get("contacted_residues", ""), "status": "CANDIDAT_3D",
                    "audit_verdict": audit_info.get("verdict"),
                    "audit_reason": audit_info.get("one_line_reason"),
                    "audit_dossier": audit_info.get("dossier_path"),
                })
        pearls.sort(key=lambda x: x.get("consensus_kcal") if x.get("consensus_kcal") is not None else 0.0)
        docked_cnt = max(docked_cnt, len(pearls))

        targets_out.append({
            "target_id": tid,
            "name": meta["name"],
            "gene": meta["gene"],
            "uniprot": meta["uniprot"],
            "chembl_target_id": meta["chembl_target_id"],
            "aging_rationale": meta["aging_rationale"],
            "n_known_actives": meta["n_known_actives"],
            "benchmark_passed": meta.get("benchmark_passed", False),
            "auroc": meta.get("auroc"),
            "ef10": meta.get("ef10"),
            "pearl_cutoff": meta.get("pearl_affinity_cutoff"),
            "box": c0["box"],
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

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_docked": total_docked,
            "total_pearls": total_pearls,
            "total_audited": max(len(audited_map), dossier_count),
            "targets_validated": targets_validated,
            "targets_total": len(targets_out),
            "targets_active": len(targets_out),
        },
        "targets": targets_out,
        "receptors": receptors_inline,
        "poses": poses_inline,
    }

    (DOCS_DIR / "data.json").write_text(json.dumps(payload), encoding="utf-8")
    (DOCS_DIR / "site_data.js").write_text("window.OAD_DATA = " + json.dumps(payload) + ";\n", encoding="utf-8")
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


_INDEX_HTML = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OpenAgingDock — Observatoire 3D de candidats anti-vieillissement</title>
  <script src="https://3Dmol.org/build/3Dmol-min.js"></script>
  <script src="site_data.js"></script>
  <style>
    :root { --bg:#0b1020; --card:#131a2e; --border:#253154; --text:#e8eefc; --muted:#95a4c9; --accent:#38bdf8; --ok:#22c55e; --warn:#f59e0b; }
    * { box-sizing:border-box; font-family:Inter,system-ui,-apple-system,sans-serif; }
    body { margin:0; background:var(--bg); color:var(--text); }
    header { padding:20px 28px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; }
    h1 { margin:0; font-size:20px; letter-spacing:-0.02em; }
    .sub { color:var(--muted); font-size:13px; margin-top:4px; }
    .wrap { max-width:1380px; margin:0 auto; padding:20px 24px; }
    .disclaimer { background:#182038; border:1px solid #854d0e; border-left:4px solid #f59e0b; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:12.5px; line-height:1.5; color:#e2e8f0; display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
    .header-right { display:flex; align-items:center; gap:12px; flex-wrap:wrap; }
    .live-pill { display:inline-flex; align-items:center; gap:8px; background:#0f1d32; border:1px solid #1e4d3b; color:#d1fae5; border-radius:999px; padding:6px 13px; font-size:12.5px; font-weight:600; cursor:pointer; transition:border-color .15s, background .15s; }
    .live-pill:hover { border-color:#34d399; background:#132742; }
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
    .join-cmd { background:#060913; border:1px solid var(--border); border-radius:8px; padding:9px 12px; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:12px; color:#7dd3fc; flex:1; min-width:260px; overflow-x:auto; white-space:nowrap; }
    .join-note { color:var(--muted); font-size:12px; margin-top:8px; }
    .btn-copy { background:#1e3a5f; border:1px solid var(--accent); color:#e0f2fe; border-radius:8px; padding:8px 14px; font-size:12px; font-weight:600; cursor:pointer; }
    .btn-copy:hover { background:#254b7a; }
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
    .grid { display:grid; grid-template-columns: 1.1fr 0.9fr; gap:16px; }
    @media (max-width: 1000px) { .grid { grid-template-columns: 1fr; } }
    .panel { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; }
    .panel h2 { margin:0 0 10px; font-size:16px; }
    .rationale { color:var(--muted); font-size:13px; line-height:1.45; margin-bottom:12px; }
    .badges { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }
    .badge { font-size:12px; padding:4px 9px; border-radius:999px; border:1px solid var(--border); background:#0f1629; }
    .badge.ok { border-color:#1e5c3a; color:#4ade80; }
    .badge.warn { border-color:#92400e; color:#fbbf24; }
    table { width:100%; border-collapse:collapse; font-size:12.5px; }
    th, td { text-align:left; padding:8px 6px; border-bottom:1px solid var(--border); }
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
    .pose-meta { margin-top:10px; font-size:12px; color:var(--muted); line-height:1.5; word-break:break-all; }
    code { background:#0b1122; padding:2px 5px; border-radius:4px; font-size:11.5px; color:#93c5fd; }
  </style>
</head>
<body>
  <header>
    <div>
      <h1>OpenAgingDock — Criblage 3D Physique sur Cibles du Vieillissement</h1>
      <div class="sub">Docking d'ensemble AutoDock Vina 1.2.7 + Active Learning + Benchmark aveugle ChEMBL</div>
    </div>
    <div class="header-right">
      <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()" title="Voir les contributeurs actifs en direct">
        <span class="live-dot idle" id="liveDot"></span>
        <span id="livePillText">Connexion au Desk…</span>
      </button>
      <div class="sub" id="updatedAt"></div>
    </div>
  </header>
  <div class="wrap">
    <div class="live-panel" id="liveNodesPanel">
      <div class="live-panel-head">
        <strong style="font-size:13.5px">Contributeurs actifs (5 dernières minutes)</strong>
        <span class="sub" id="livePanelSummary"></span>
      </div>
      <table>
        <thead>
          <tr>
            <th>Contributeur</th>
            <th>Mode</th>
            <th>Machine / Modèle</th>
            <th>Cible &amp; Shard</th>
            <th>Dockings session</th>
            <th>Dernier signal</th>
          </tr>
        </thead>
        <tbody id="liveNodesBody"></tbody>
      </table>
    </div>
    <div class="disclaimer">
      <span><strong>⚠️ Hypothèses <em>in silico</em> uniquement</strong> — Les scores de docking 3D (kcal/mol) sont des prédictions physiques, pas une preuve d'efficacité. Échelle de validation :</span>
      <span class="ladder">
        <span class="step-chip">1. CANDIDAT 3D</span> →
        <span class="step-chip">2. AUDITÉ IA (littérature &amp; sécurité)</span> →
        <span class="step-chip">3. VALIDÉ LABO (IC50 expérimental)</span>
      </span>
    </div>
    <div class="join-box">
      <div class="join-top">
        <div style="font-size:13px;font-weight:600;color:#e2e8f0">⚡ Rejoindre l'effort scientifique en 30 secondes :</div>
        <div class="join-tabs">
          <button type="button" class="join-tab active" data-join="agent" onclick="setJoinMode('agent')">🤖 Agent IA</button>
          <button type="button" class="join-tab" data-join="win" onclick="setJoinMode('win')">💻 CPU Windows</button>
          <button type="button" class="join-tab" data-join="unix" onclick="setJoinMode('unix')">💻 CPU Mac / Linux</button>
          <span class="join-tab soon" title="Uni-Dock CUDA prévu en V2">🎮 GPU (bientôt)</span>
          <a class="join-link" href="join.txt" target="_blank" style="margin-left:6px">Guide complet (join.txt)</a>
        </div>
      </div>
      <div class="join-row">
        <div class="join-cmd" id="joinCmd"></div>
        <button type="button" class="btn-copy" id="copyBtn" onclick="copyJoinCmd()">Copier pour ton agent</button>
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
        <table>
          <thead>
            <tr>
              <th>Molécule</th>
              <th>Phase</th>
              <th>Score (kcal/mol)</th>
              <th>Tanimoto</th>
              <th>QED</th>
              <th>Statut</th>
            </tr>
          </thead>
          <tbody id="hitsBody"></tbody>
        </table>
      </div>
      <div class="panel">
        <h2>Visualiseur 3D de la poche catalytique</h2>
        <div id="viewer3d"></div>
        <div class="pose-meta" id="poseMeta">Clique sur une molécule avec vue 3D pour l'inspecter dans la poche.</div>
      </div>
    </div>
  </div>

<script>
const DATA = window.OAD_DATA;
const OAD_DESK_URL = __OAD_DESK_URL__;
const OAD_DESK_KEY = __OAD_DESK_KEY__;
let activeTargetIdx = 0;
let activeJoinMode = "agent";
let viewer = null;

function escHtml(val) {
  return String(val ?? "").replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

function getSiteBase() {
  if (window.location.protocol === "http:" || window.location.protocol === "https:") {
    const cleanPath = window.location.pathname.replace(/\\/index\\.html$/, "").replace(/\\/+$/, "");
    return window.location.origin + cleanPath;
  }
  return "https://mrzaow.github.io/open-aging-dock";
}

function setJoinMode(mode) {
  activeJoinMode = mode;
  const base = getSiteBase();
  const configs = {
    agent: {
      cmd: `Read ${base}/join.txt and follow it.`,
      btn: "Copier pour ton agent",
      note: "Colle cette phrase dans Antigravity, Claude Code, Codex, Cursor ou Gemini CLI. L'agent peut auditer les candidats ou lancer le calcul CPU."
    },
    win: {
      cmd: `irm ${base}/join.ps1 | iex`,
      btn: "Copier PowerShell",
      note: "PowerShell Windows · 0 token IA · Laisse 2 cœurs CPU libres en basse priorité · Aucun compte GitHub requis · Ctrl+C pour arrêter."
    },
    unix: {
      cmd: `curl -sSL ${base}/join.sh | bash`,
      btn: "Copier Terminal",
      note: "Terminal macOS / Linux · 0 token IA · Laisse 2 cœurs CPU libres en basse priorité · Aucun compte GitHub requis · Ctrl+C pour arrêter."
    }
  };
  const cfg = configs[mode] || configs.agent;
  document.getElementById("joinCmd").textContent = cfg.cmd;
  document.getElementById("copyBtn").textContent = cfg.btn;
  document.getElementById("joinNote").textContent = cfg.note;
  document.querySelectorAll(".join-tab[data-join]").forEach(el => {
    el.classList.toggle("active", el.getAttribute("data-join") === mode);
  });
}

function toggleLivePanel() {
  document.getElementById("liveNodesPanel").classList.toggle("open");
}

function formatAgo(isoStr) {
  if (!isoStr) return "-";
  const sec = Math.max(0, Math.round((Date.now() - Date.parse(isoStr)) / 1000));
  if (sec < 60) return `il y a ${sec}s`;
  return `il y a ${Math.round(sec / 60)} min`;
}

async function refreshLiveStatus() {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  const tbody = document.getElementById("liveNodesBody");
  const summaryEl = document.getElementById("livePanelSummary");
  if (!OAD_DESK_URL || !OAD_DESK_KEY) {
    pillText.textContent = "Desk hors-ligne";
    return;
  }
  try {
    const headers = { "apikey": OAD_DESK_KEY, "Content-Type": "application/json" };
    if (OAD_DESK_KEY.startsWith("eyJ")) headers["Authorization"] = "Bearer " + OAD_DESK_KEY;
    const resp = await fetch(`${OAD_DESK_URL}/rest/v1/rpc/oad_live_status`, {
      method: "POST",
      headers,
      body: JSON.stringify({ p_window_minutes: 5 })
    });
    if (!resp.ok) throw new Error("HTTP " + resp.status);
    const st = await resp.json();
    const total = st.active_total || 0;
    const cores = st.total_cores || 0;
    const agents = st.active_agent || 0;
    const cpuNodes = st.active_cpu || 0;
    if (total === 0) {
      dot.classList.add("idle");
      pillText.textContent = "0 nœud actif — sois le premier à rejoindre !";
      summaryEl.textContent = "Aucun contributeur connecté ces 5 dernières minutes";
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
          <td><strong>${escHtml(n.node_name)}</strong></td>
          <td><span class="mode-badge mode-${mode}">${mode}</span></td>
          <td>${escHtml(machine)}</td>
          <td><code>${escHtml(work)}</code></td>
          <td>${(n.docked_count || 0).toLocaleString()}</td>
          <td style="color:var(--muted)">${formatAgo(n.last_seen_at)}</td>
        </tr>`;
      }).join("");
    }
  } catch (_err) {
    dot.classList.add("idle");
    pillText.textContent = "Statut live indisponible";
  }
}

function init() {
  setJoinMode("agent");
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = "Mis à jour : " + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  const s = DATA.summary;
  const valLabel = (s.targets_validated !== undefined && s.targets_total !== undefined)
    ? `${s.targets_validated} / ${s.targets_total}`
    : s.targets_active;
  document.getElementById("summaryStats").innerHTML = [
    ["Dockings 3D réalisés", s.total_docked.toLocaleString()],
    ["Candidats 3D vérifiés", s.total_pearls.toLocaleString()],
    ["Dossiers audités IA", (s.total_audited ?? 0).toLocaleString()],
    ["Cibles validées (AUROC ≥ 0,70)", valLabel]
  ].map(([k,v]) => `<div class="stat"><div class="k">${k}</div><div class="v">${v}</div></div>`).join("");

  renderTabs();
  selectTarget(0);
}

function renderTabs() {
  const el = document.getElementById("targetTabs");
  el.innerHTML = DATA.targets.map((t, i) =>
    `<button class="tab ${i===activeTargetIdx?'active':''}" onclick="selectTarget(${i})">${t.gene} (${t.target_id}) — ${t.docked_count} dockés</button>`
  ).join("");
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

function getStatusPill(row) {
  if (row.audit_verdict === "PROMISING_NOVEL") {
    return `<span class="pill audit-ok">AUDITÉ IA · PROMETTEUR</span>`;
  }
  if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") {
    return `<span class="pill audit-rej">AUDITÉ IA · ÉCARTÉ</span>`;
  }
  if (row.audit_verdict) {
    return `<span class="pill audit-other">AUDITÉ IA</span>`;
  }
  const st = String(row.status || "");
  if (st === "CANDIDAT_3D" || st === "PASS_PEARL" || st === "PEARL") {
    return `<span class="pill cand3d">CANDIDAT 3D</span>`;
  }
  if (st === "PASS_STRONG_HIT") {
    return `<span class="pill hit">HIT FORT 3D</span>`;
  }
  if (st.startsWith("FAIL_")) {
    return `<span class="pill fail">ÉCHEC STAGE 2</span>`;
  }
  return `<span class="pill s1">STAGE 1</span>`;
}

function selectTarget(idx) {
  activeTargetIdx = idx;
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
  const tbody = document.getElementById("hitsBody");
  tbody.innerHTML = allRows.map((row, rIdx) => {
    const sc = row.consensus_kcal ?? row.score_kcal;
    const has3d = !!DATA.poses[row.id];
    return `<tr class="${has3d?'clickable':''}" onclick="showPose('${t.target_id}','${row.id}',${rIdx})">
      <td><strong>${row.name}</strong><br><span style="color:#7c8db5;font-size:11px">${row.source}</span></td>
      <td>${row.phase || '-'}</td>
      <td><strong>${sc}</strong></td>
      <td>${row.max_tanimoto ?? '-'}</td>
      <td>${row.qed ?? '-'}</td>
      <td>${getStatusPill(row)}</td>
    </tr>`;
  }).join("");

  const firstWithPose = allRows.findIndex(r => !!DATA.poses[r.id]);
  if (firstWithPose >= 0) {
    showPose(t.target_id, allRows[firstWithPose].id, firstWithPose);
  } else {
    renderReceptorOnly(t);
  }
}

function renderReceptorOnly(t) {
  const el = document.getElementById("viewer3d");
  if (!viewer) viewer = $3Dmol.createViewer(el, { backgroundColor: "#060913" });
  viewer.clear();
  const rec = DATA.receptors[t.target_id];
  if (rec) {
    viewer.addModel(rec, "pdb");
    viewer.setStyle({}, { cartoon: { color: "spectrum", opacity: 0.85 } });
    viewer.zoomTo({ within: { distance: 12, sel: { x: t.box.center_x, y: t.box.center_y, z: t.box.center_z } } });
    viewer.render();
  }
}

function showPose(tid, poseId, rowIdx) {
  const t = DATA.targets[activeTargetIdx];
  const allRows = getSortedRows(t);
  const row = allRows[rowIdx];
  const pose = DATA.poses[poseId];
  const rec = DATA.receptors[tid];
  if (!pose || !rec) return;

  const el = document.getElementById("viewer3d");
  if (!viewer) viewer = $3Dmol.createViewer(el, { backgroundColor: "#060913" });
  viewer.clear();
  const mRec = viewer.addModel(rec, "pdb");
  viewer.setStyle({ model: mRec }, { cartoon: { color: "#475569", opacity: 0.78 } });
  const mLig = viewer.addModel(pose, "pdbqt");
  viewer.setStyle({ model: mLig }, { stick: { colorscheme: "greenCarbon", radius: 0.24 } });
  viewer.setStyle({ model: mRec, within: { distance: 4.5, sel: { model: mLig } } }, { cartoon: { color: "#475569", opacity: 0.78 }, stick: { colorscheme: "Jmol", radius: 0.12 } });
  viewer.zoomTo({ model: mLig }, 700);
  viewer.render();

  const auditLine = row.audit_verdict
    ? `<br>Audit IA : <code>${row.audit_verdict}</code> — ${row.audit_reason || ''}`
    : '';
  document.getElementById("poseMeta").innerHTML = `
    <strong>${row.name}</strong> (${row.phase}) — Score : <code>${row.consensus_kcal ?? row.score_kcal} kcal/mol</code> |
    Tanimoto max ChEMBL : <code>${row.max_tanimoto}</code> |
    Contacts : <code>${row.contacts || '-'}</code> (polaires : <code>${row.polar || '-'}</code>)<br>
    Résidus : <code>${row.residues || 'calcul en Stage 2'}</code>
    ${auditLine}<br>
    SMILES : <code>${row.smiles}</code>
  `;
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

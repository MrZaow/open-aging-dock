"""Editorial Emerald HTML/CSS/JS templates for OpenAgingLab's 5 focused pages."""

from __future__ import annotations

import json
from pathlib import Path

_FINALIST_2D_SMILES = {
    "15pgdh_BROAD_02565": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
    "ephx2_BROAD_02802": "O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21",
    "ephx2_CHEMBL2107826": "O=C(Nc1ccc(C[C@@H]2CC[C@H]([C@H](O)c3ccccc3)N2)cc1)[C@@H]1CCc2nccc(=O)n21",
}


def _write_finalist_2d_svgs(docs_dir: Path) -> None:
    """Render clean 2D chemical structure SVGs for priority candidates using RDKit."""
    try:
        from rdkit import Chem
        from rdkit.Chem import AllChem
        from rdkit.Chem.Draw import rdMolDraw2D
    except ImportError:
        return

    out_dir = docs_dir / "mol_2d"
    out_dir.mkdir(parents=True, exist_ok=True)
    for mol_id, smiles in _FINALIST_2D_SMILES.items():
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            continue
        AllChem.Compute2DCoords(mol)
        drawer = rdMolDraw2D.MolDraw2DSVG(360, 160)
        opts = drawer.drawOptions()
        opts.clearBackground = False
        opts.padding = 0.08
        opts.bondLineWidth = 1.6
        drawer.DrawMolecule(mol)
        drawer.FinishDrawing()
        (out_dir / f"{mol_id}.svg").write_text(drawer.GetDrawingText(), encoding="utf-8")


def _render_nav(active_page: str) -> str:
    cls = lambda p: ' class="active"' if active_page == p else ""
    cls_join = "btn-primary nav-btn active" if active_page == "join" else "btn-primary nav-btn"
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
        <a href="targets.html"{cls("targets")} data-i18n="navTargets">Targets</a>
        <a href="results.html"{cls("results")} data-i18n="navResults">Candidates</a>
        <a href="method.html"{cls("method")} data-i18n="navMethod">Method</a>
      </div>
      <div class="header-right">
        <a class="{cls_join}" href="join.html" data-i18n="navContribute">Contribute</a>
        <div class="lang-toggle" id="langToggle" role="group" aria-label="Language">
          <button type="button" class="lang-btn" data-lang="en" onclick="setLang('en')">EN</button>
          <button type="button" class="lang-btn" data-lang="fr" onclick="setLang('fr')">FR</button>
        </div>
      </div>
    </div>
    <div class="mobile-nav">
      <a href="targets.html"{cls_mob("targets")} data-i18n="navTargets">Targets</a>
      <a href="results.html"{cls_mob("results")} data-i18n="navResults">Candidates</a>
      <a href="method.html"{cls_mob("method")} data-i18n="navMethod">Method</a>
    </div>
  </nav>"""


def _render_footer() -> str:
    return """    <footer class="site-footer">
      <div style="display:inline-flex;align-items:center;gap:8px">
        <img src="logo.svg" alt="OpenAgingLab logo" width="20" height="20" />
        <strong style="color:var(--text)">OpenAgingLab</strong> · <span data-i18n="footerTag">Open-source computational &amp; AI longevity lab</span>
      </div>
      <div class="footer-links">
        <a href="./" data-i18n="navHome">Home</a>
        <a href="targets.html" data-i18n="navTargets">Targets</a>
        <a href="results.html" data-i18n="navResults">Candidates</a>
        <a href="method.html" data-i18n="navMethod">Method</a>
        <a href="join.html" data-i18n="navContribute">Contribute</a>
        <a href="method.html#about" data-i18n="navAbout">About</a>
        <a href="mailto:contact@openaginglab.org">contact@openaginglab.org</a>
        <a href="https://github.com/MrZaow/open-aging-dock" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="join.txt" target="_blank">join.txt</a>
      </div>
    </footer>"""


def _render_dossier_modal() -> str:
    return """  <div class="modal-backdrop" id="dossierModal" onclick="if(event.target===this) closeDossier()">
    <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="dossierTitle">
      <div class="modal-head">
        <strong id="dossierTitle" style="font-size:15.5px">AI Audit Dossier</strong>
        <button type="button" class="modal-close" onclick="closeDossier()" aria-label="Close">✕</button>
      </div>
      <div class="modal-body" id="dossierBody"></div>
    </div>
  </div>"""


_COMMON_CSS = r"""    :root {
      --bg:#FFFFFF;
      --card:#FFFFFF;
      --surface:#F8FAF9;
      --surface-alt:#F3F6F4;
      --border:#E5E7EB;
      --border-strong:#D1D5DB;
      --text:#111827;
      --text-2:#374151;
      --muted:#6B7280;
      --accent:#059669;
      --accent-dark:#047857;
      --accent-hover:#065F46;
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
    html, body {
      margin:0;
      background:radial-gradient(960px 360px at 50% -140px, rgba(5,150,105,0.055), transparent 72%), var(--bg);
      color:var(--text);
      font-family:var(--sans);
      font-size:15.5px;
      line-height:1.6;
      -webkit-font-smoothing:antialiased;
      overflow-x:clip;
      -webkit-tap-highlight-color:rgba(5,150,105,.15);
    }
    .h-scroll { width:100%; overflow-x:auto; -webkit-overflow-scrolling:touch; }
    code, .mono { font-family:var(--mono); }
    code { background:var(--surface-alt); border:1px solid var(--border); padding:2px 6px; border-radius:6px; font-size:13px; color:#1F2937; }
    .sub { color:var(--muted); font-size:14.5px; line-height:1.55; }
    .sub-mini { color:var(--muted); font-size:13px; line-height:1.5; }
    .wrap { max-width:1120px; margin:0 auto; padding:32px 28px 64px; }
    .wrap-wide { max-width:1280px; margin:0 auto; padding:24px 28px 56px; }

    /* Sticky Editorial Navbar */
    .nav { position:sticky; top:0; z-index:80; background:rgba(255,255,255,.94); backdrop-filter:blur(12px); border-bottom:1px solid var(--border); }
    .nav-inner { max-width:1180px; margin:0 auto; padding:12px 28px; display:flex; justify-content:space-between; align-items:center; gap:18px; flex-wrap:wrap; }
    .brand { display:inline-flex; align-items:center; gap:10px; text-decoration:none; color:var(--text); font-weight:700; font-size:17px; letter-spacing:-0.02em; flex-shrink:0; }
    .brand svg { width:27px; height:27px; flex-shrink:0; }
    .nav-links { display:flex; align-items:center; gap:26px; flex-wrap:wrap; }
    .nav-links a { color:var(--text-2); text-decoration:none; font-size:14.5px; font-weight:500; transition:color .15s; }
    .nav-links a:hover, .nav-links a.active { color:var(--accent-dark); font-weight:600; }
    .header-right { display:flex; align-items:center; gap:10px; flex-wrap:wrap; }
    .nav-btn { padding:7px 15px !important; font-size:13.5px !important; border-radius:9px !important; }
    .mobile-nav { display:none; border-top:1px solid var(--border); padding:9px 14px; gap:24px; justify-content:center; overflow-x:auto; background:rgba(255,255,255,.98); }
    .mobile-nav a { color:var(--text-2); text-decoration:none; font-size:13.5px; font-weight:500; white-space:nowrap; }
    .mobile-nav a.active { color:var(--accent-dark); font-weight:700; }

    /* Buttons & Controls */
    .btn-primary { display:inline-flex; align-items:center; justify-content:center; gap:7px; background:var(--accent-dark); color:#FFFFFF; border:1px solid var(--accent-dark); border-radius:10px; padding:10px 18px; font-size:14.5px; font-weight:600; cursor:pointer; text-decoration:none; transition:background .15s; white-space:nowrap; }
    .btn-primary:hover { background:var(--accent-hover); }
    .btn-primary.active { box-shadow:0 0 0 2px #A7F3D0; }
    .btn-secondary { display:inline-flex; align-items:center; justify-content:center; gap:7px; background:var(--card); color:var(--text); border:1px solid var(--border-strong); border-radius:10px; padding:10px 16px; font-size:14.5px; font-weight:600; cursor:pointer; text-decoration:none; transition:background .15s, border-color .15s; white-space:nowrap; }
    .btn-secondary:hover { background:var(--surface-alt); border-color:#9CA3AF; }
    .btn-mini { display:inline-flex; align-items:center; gap:5px; background:var(--card); border:1px solid var(--border-strong); color:var(--text-2); border-radius:8px; padding:6px 12px; font-size:13px; font-weight:600; cursor:pointer; text-decoration:none; vertical-align:middle; transition:border-color .15s, color .15s, background .15s; white-space:nowrap; }
    .btn-mini:hover { background:var(--accent-soft); border-color:var(--accent); color:var(--accent-dark); }

    .lang-toggle { display:inline-flex; background:var(--surface-alt); border:1px solid var(--border); border-radius:999px; padding:2px; gap:2px; }
    .lang-btn { background:transparent; border:0; color:var(--muted); border-radius:999px; padding:4px 10px; font-size:12px; font-weight:700; cursor:pointer; }
    .lang-btn.active { background:var(--card); color:var(--text); box-shadow:0 1px 2px rgba(17,24,39,.08); }

    .live-pill { display:inline-flex; align-items:center; gap:8px; background:var(--accent-soft); border:1px solid var(--accent-border); color:var(--accent-hover); border-radius:999px; padding:6px 14px; font-size:13px; font-weight:600; cursor:pointer; transition:background .15s, border-color .15s; }
    .live-pill:hover { background:#D1FAE5; border-color:#6EE7B7; }
    .live-dot { width:8px; height:8px; border-radius:50%; background:#10B981; box-shadow:0 0 0 0 rgba(16,185,129,.6); animation:oadPulse 2s infinite; flex-shrink:0; }
    .live-dot.idle { background:#9CA3AF; animation:none; box-shadow:none; }
    @keyframes oadPulse { 0%{box-shadow:0 0 0 0 rgba(16,185,129,.55)} 70%{box-shadow:0 0 0 6px rgba(16,185,129,0)} 100%{box-shadow:0 0 0 0 rgba(16,185,129,0)} }

    /* Page Headers */
    .page-head { padding:6px 0 22px; border-bottom:1px solid var(--border); margin-bottom:28px; display:flex; justify-content:space-between; align-items:flex-end; gap:18px; flex-wrap:wrap; }
    .page-head h1 { margin:0 0 10px; font-family:var(--serif); font-weight:500; font-size:clamp(32px, 4vw, 46px); line-height:1.08; letter-spacing:-0.025em; }
    .page-head h1 em { font-style:italic; color:var(--accent-dark); font-weight:500; }
    .page-lead { font-size:16.5px; line-height:1.6; color:var(--text-2); margin:0; max-width:740px; }

    /* Editorial Sections & Cards */
    .sec-block { margin-bottom:44px; scroll-margin-top:84px; }
    .sec-head { display:flex; justify-content:space-between; align-items:baseline; gap:14px; flex-wrap:wrap; margin-bottom:16px; }
    .sec-title { margin:0; font-family:var(--serif); font-weight:500; font-size:clamp(24px, 2.4vw, 30px); letter-spacing:-0.015em; color:var(--text); }
    .sec-link { color:var(--accent-dark); font-size:14.5px; font-weight:600; text-decoration:none; white-space:nowrap; }
    .sec-link:hover { text-decoration:underline; }
    .panel { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:24px; min-width:0; margin-bottom:24px; }

    /* Unified 4-Column KPI Bar */
    .kpi-strip {
      display:grid;
      grid-template-columns:repeat(4, minmax(0, 1fr));
      background:var(--card);
      border:1px solid var(--border);
      border-radius:14px;
      margin-bottom:44px;
      overflow:hidden;
    }
    .kpi-cell { padding:22px 24px; border-right:1px solid var(--border); }
    .kpi-cell:last-child { border-right:0; }
    .kpi-num { font-family:var(--serif); font-size:36px; font-weight:500; color:var(--text); font-variant-numeric:tabular-nums; line-height:1.1; letter-spacing:-0.02em; }
    .kpi-label { font-size:13.5px; color:var(--muted); margin-top:6px; font-weight:500; }

    /* Home Hero */
    .hero-home { max-width:860px; margin:0 auto 38px; padding:18px 0 8px; text-align:center; }
    .hero-home h1 { margin:16px 0 14px; font-family:var(--serif); font-weight:500; font-size:clamp(38px, 4.8vw, 56px); line-height:1.06; letter-spacing:-0.025em; color:var(--text); }
    .hero-home h1 em { font-style:italic; color:var(--accent-dark); font-weight:500; }
    .hero-sub { font-size:17.5px; line-height:1.58; color:var(--text-2); margin:0 auto 22px; max-width:640px; }
    .hero-cta-row { display:flex; align-items:center; justify-content:center; gap:10px; flex-wrap:wrap; margin:0; }
    .cmd-caption { font-size:13px; color:var(--muted); margin:0 0 10px; text-align:center; }

    /* Copyable Command Box (zero horizontal scrollbar) */
    .cmd-box { max-width:740px; margin:0 auto; text-align:left; }
    .hero-cmd-bar { display:flex; align-items:stretch; background:var(--card); border:1px solid var(--border-strong); border-radius:12px; overflow:hidden; box-shadow:0 4px 18px rgba(17,24,39,.04); }
    .cmd-mode-slot { display:flex; align-items:center; padding:6px; background:var(--surface); border-right:1px solid var(--border); flex-shrink:0; }
    .seg-track { display:inline-flex; gap:2px; background:var(--surface-alt); border:1px solid var(--border); border-radius:9px; padding:3px; }
    .seg-btn { background:transparent; border:0; color:var(--text-2); border-radius:6px; padding:6px 12px; font-size:13px; font-weight:600; cursor:pointer; transition:background .12s, color .12s, box-shadow .12s; white-space:nowrap; }
    .seg-btn:hover { color:var(--text); }
    .seg-btn.active { background:#FFFFFF; color:var(--text); box-shadow:0 1px 3px rgba(17,24,39,.10), 0 0 0 1px rgba(17,24,39,.05); }
    .hero-cmd-text { flex:1; min-width:0; padding:13px 16px; font-family:var(--mono); font-size:13.5px; color:var(--text); white-space:pre-wrap; overflow-wrap:anywhere; word-break:break-word; display:flex; align-items:center; background:#FFFFFF; }
    .hero-cmd-btn { background:var(--accent-dark); border:0; color:#FFFFFF; padding:13px 20px; font-size:14px; font-weight:600; cursor:pointer; white-space:nowrap; flex-shrink:0; transition:background .15s; }
    .hero-cmd-btn:hover { background:var(--accent-hover); }
    .hero-quick-links { display:flex; justify-content:center; align-items:center; flex-wrap:wrap; gap:10px 22px; margin-top:16px; font-size:14px; color:var(--muted); }
    .hero-quick-links a { color:var(--text-2); font-weight:600; text-decoration:none; }
    .hero-quick-links a:hover { color:var(--accent-dark); text-decoration:underline; }

    /* Live Panel */
    .live-panel { background:var(--card); border:1px solid var(--border-strong); border-radius:14px; padding:18px 22px; margin-bottom:24px; display:none; box-shadow:0 8px 24px rgba(17,24,39,.05); }
    .live-panel.open { display:block; }
    .live-panel-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; gap:10px; flex-wrap:wrap; }

    /* Active Campaigns & Reserve Strip */
    .campaigns-3 { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:16px; margin-bottom:16px; }
    .camp-card-clean { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:22px 24px; display:flex; flex-direction:column; justify-content:space-between; gap:14px; transition:border-color .15s, box-shadow .15s; }
    .camp-card-clean:hover { border-color:var(--accent-border); box-shadow:0 4px 18px rgba(5,150,105,.06); }
    .camp-top { display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; }
    .camp-card-clean h3 { margin:0; font-family:var(--serif); font-weight:500; font-size:24px; letter-spacing:-0.015em; color:var(--text); }
    .camp-desc { margin:0; font-size:14.5px; color:var(--text-2); line-height:1.5; }
    .camp-stat { font-family:var(--mono); font-size:13px; color:var(--muted); }
    .camp-link { color:var(--accent-dark); font-weight:600; font-size:14px; text-decoration:none; align-self:flex-start; }
    .camp-link:hover { text-decoration:underline; }

    .reserve-strip { background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:14px 18px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px; }
    .reserve-label { font-family:var(--mono); font-size:12px; font-weight:600; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); }
    .reserve-list { display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
    .reserve-chip { display:inline-flex; align-items:center; gap:7px; background:var(--card); border:1px solid var(--border); border-radius:8px; padding:6px 12px; text-decoration:none; color:var(--text); font-size:13.5px; font-weight:600; transition:border-color .15s, background .15s; }
    .reserve-chip:hover { border-color:var(--accent-border); background:var(--accent-soft); color:var(--accent-dark); }
    .reserve-chip .au { font-family:var(--mono); font-size:12px; color:var(--accent-dark); font-weight:700; }

    /* Home Mission Funnel & 8-Target Progress Grid */
    .mission-card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:20px 22px; margin-bottom:40px; }
    .mission-head { display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:10px 18px; margin-bottom:16px; }
    .mission-goal { font-family:var(--serif); font-size:21px; font-weight:500; color:var(--text); line-height:1.25; }
    .mission-sub { font-size:13.5px; color:var(--text-2); margin-top:4px; }
    .mission-pill { font-family:var(--mono); font-size:12px; font-weight:600; padding:5px 11px; border-radius:999px; background:var(--accent-soft); border:1px solid var(--accent-border); color:var(--accent-dark); white-space:nowrap; }
    .pipe-grid { display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:10px; }
    .pipe-step { position:relative; background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:14px 14px; display:flex; flex-direction:column; gap:5px; }
    .pipe-step.final { background:var(--accent-soft); border-color:var(--accent-border); }
    .pipe-k { font-family:var(--mono); font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); }
    .pipe-step.final .pipe-k { color:var(--accent-dark); }
    .pipe-num { font-family:var(--serif); font-size:32px; font-weight:500; color:var(--text); font-variant-numeric:tabular-nums; line-height:1.08; letter-spacing:-0.02em; }
    .pipe-extra { font-family:var(--sans); font-size:13px; font-weight:600; color:var(--accent-dark); margin-left:6px; vertical-align:middle; }
    .pipe-lbl { font-size:14px; font-weight:600; color:var(--text); line-height:1.3; }
    .pipe-sub { font-size:12.5px; color:var(--text-2); line-height:1.45; margin-top:4px; }
    .pipe-cta { margin-top:auto; padding-top:6px; font-size:12.5px; }
    .pipe-cta a { color:var(--accent-dark); font-weight:600; text-decoration:none; }
    .pipe-cta a:hover { text-decoration:underline; }

    .target-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:14px; }
    .tprog-card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:16px 18px; display:flex; flex-direction:column; gap:11px; transition:border-color .15s, box-shadow .15s; }
    .tprog-card:hover { border-color:var(--accent-border); box-shadow:0 4px 16px rgba(5,150,105,.05); }
    .tprog-title { margin:0; font-family:var(--serif); font-weight:500; font-size:21px; color:var(--text); line-height:1.2; display:flex; align-items:baseline; gap:8px; flex-wrap:wrap; }
    .tprog-gene { font-family:var(--mono); font-size:12px; font-weight:600; color:var(--muted); }
    .mseg-bar { display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:5px; height:6px; }
    .mseg { border-radius:999px; background:var(--surface-alt); border:1px solid var(--border); }
    .mseg.done { background:var(--accent); border-color:var(--accent); }
    .mseg.active { background:#93C5FD; border-color:#60A5FA; }
    .tprog-stage { font-size:12.5px; font-weight:600; color:var(--text-2); }
    .tprog-meta { font-family:var(--mono); font-size:12.5px; color:var(--muted); }
    .tprog-foot { display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; padding-top:8px; border-top:1px solid var(--border); margin-top:auto; font-size:13.5px; }
    .tprog-lead { color:var(--text-2); overflow-wrap:anywhere; }
    .tprog-lead strong { color:var(--text); font-weight:600; }
    .tstatus-grid { display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-bottom:14px; }
    .tstatus-box { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:10px 12px; font-size:13px; line-height:1.45; color:var(--text-2); }
    .tstatus-box.ok { background:var(--accent-soft); border-color:var(--accent-border); }
    .tstatus-k { font-family:var(--mono); font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); margin-bottom:3px; }

    /* Home Bench Snapshot */
    .bench-snap-list { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:16px; }
    .bench-snap-card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 22px; display:flex; flex-direction:column; gap:10px; }
    .bench-snap-card:hover { border-color:var(--border-strong); }
    .bench-snap-stat { font-family:var(--mono); font-size:13.5px; color:var(--accent-dark); font-weight:600; }
    .bench-snap-story { margin:0; font-size:13.5px; line-height:1.55; color:var(--text-2); }

    /* Badges & Status Pills */
    .badge { font-family:var(--mono); font-size:12px; padding:4px 10px; border-radius:999px; border:1px solid var(--border); background:var(--surface-alt); color:var(--text-2); display:inline-flex; align-items:center; gap:5px; }
    .badge.ok { background:var(--accent-soft); border-color:var(--accent-border); color:var(--accent-hover); font-weight:600; }
    .badge.warn { background:var(--warn-soft); border-color:var(--warn-border); color:var(--warn); font-weight:600; }
    .badge.bad { background:var(--bad-soft); border-color:var(--bad-border); color:var(--bad); font-weight:600; }
    .pill { display:inline-block; padding:3px 9px; border-radius:999px; font-size:12px; font-weight:600; white-space:nowrap; }
    .pill.ok, .pill.audit-ok, .pill.cand3d { background:var(--accent-soft); color:var(--accent-hover); border:1px solid var(--accent-border); }
    .pill.warn, .pill.fail { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); }
    .pill.audit-rej, .pill.bad { background:var(--bad-soft); color:var(--bad); border:1px solid var(--bad-border); }
    .pill.audit-other { background:var(--indigo-soft); color:var(--indigo); border:1px solid var(--indigo-border); }
    .pill.hit { background:#EFF6FF; color:#1D4ED8; border:1px solid #BFDBFE; }
    .pill.s1, .pill.neutral { background:var(--surface-alt); color:var(--text-2); border:1px solid var(--border); }
    .pill.md-ok { background:var(--accent-soft); color:var(--accent-hover); border:1px solid var(--accent-border); }
    .pill.md-warn { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); }
    .pill.md-bad { background:var(--bad-soft); color:var(--bad); border:1px solid var(--bad-border); }

    /* Tables */
    table { width:100%; border-collapse:collapse; font-size:14.5px; }
    th, td { text-align:left; padding:12px 14px; border-bottom:1px solid var(--border); vertical-align:middle; }
    th { color:var(--muted); font-family:var(--mono); font-weight:600; font-size:12px; text-transform:uppercase; letter-spacing:0.04em; background:var(--surface); white-space:nowrap; }
    tbody tr:last-child td { border-bottom:0; }
    .num, .num-col { font-family:var(--mono); font-variant-numeric:tabular-nums; white-space:nowrap; }
    tr.clickable { cursor:pointer; }
    tr.clickable:hover { background:var(--surface); }
    tr.selected { background:var(--accent-soft); }
    .tbl-card { background:var(--card); border:1px solid var(--border); border-radius:14px; overflow:hidden; }
    .tbl-card.h-scroll { overflow-x:auto; overflow-y:hidden; -webkit-overflow-scrolling:touch; }
    .tbl-foot { padding:12px 16px; border-top:1px solid var(--border); background:var(--surface); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; font-size:13.5px; color:var(--muted); }

    .mode-badge { display:inline-block; padding:3px 9px; border-radius:6px; font-size:11.5px; font-weight:700; text-transform:uppercase; font-family:var(--mono); }
    .mode-cpu { background:#EFF6FF; color:#1D4ED8; border:1px solid #BFDBFE; }
    .mode-agent { background:var(--indigo-soft); color:var(--indigo); border:1px solid var(--indigo-border); }
    .mode-gpu { background:var(--accent-soft); color:var(--accent-dark); border:1px solid var(--accent-border); }
    .gh-handle { color:var(--indigo); text-decoration:none; font-weight:700; }
    .gh-handle:hover { text-decoration:underline; }

    /* Accordion / Drawers */
    details.ed-accordion { border:1px solid var(--border); border-radius:12px; background:var(--surface); margin-top:10px; }
    details.ed-accordion summary { cursor:pointer; list-style:none; padding:12px 16px; font-size:14.5px; font-weight:600; color:var(--text-2); display:flex; justify-content:space-between; align-items:center; gap:10px; }
    details.ed-accordion summary::-webkit-details-marker { display:none; }
    details.ed-accordion summary::after { content:"+"; font-family:var(--mono); font-size:16px; color:var(--muted); flex-shrink:0; }
    details.ed-accordion[open] summary::after { content:"−"; color:var(--accent-dark); }
    details.ed-accordion[open] summary { color:var(--accent-dark); border-bottom:1px solid var(--border); background:var(--card); border-radius:12px 12px 0 0; }
    .ed-acc-body { padding:14px 16px; font-size:14px; line-height:1.6; color:var(--text-2); overflow-wrap:anywhere; }
    .ed-tech-row { margin-top:8px; padding-top:8px; border-top:1px dashed var(--border); }
    .ed-tech-row:first-child { margin-top:0; padding-top:0; border-top:0; }

    /* Anchor Jump Bar & Filters */
    .jump-bar { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:24px; }
    .jump-pill { background:var(--surface); border:1px solid var(--border); color:var(--text-2); border-radius:999px; padding:6px 14px; font-size:13.5px; font-weight:600; text-decoration:none; transition:border-color .15s, background .15s; }
    .jump-pill:hover { border-color:var(--accent-border); background:var(--accent-soft); color:var(--accent-dark); }
    .filter-pills { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:16px; }
    .f-pill { background:var(--surface); border:1px solid var(--border); color:var(--text-2); border-radius:9px; padding:7px 14px; font-size:13.5px; font-weight:600; cursor:pointer; transition:all .12s; }
    .f-pill:hover { border-color:var(--border-strong); color:var(--text); }
    .f-pill.active { background:var(--text); border-color:var(--text); color:#FFFFFF; }

    /* Leads & Labs Page */
    .lab-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:18px; }
    .lead-card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:22px 24px; display:flex; flex-direction:column; gap:14px; transition:border-color .15s; }
    .lead-card:hover { border-color:var(--border-strong); }
    .lead-head { display:flex; align-items:flex-start; justify-content:space-between; gap:10px; flex-wrap:wrap; }
    .lead-title { font-family:var(--serif); font-size:24px; font-weight:500; color:var(--text); line-height:1.15; }
    .lead-target { font-family:var(--mono); font-size:12.5px; color:var(--muted); margin-top:4px; }
    .lead-status { font-size:12.5px; font-weight:600; padding:4px 11px; border-radius:999px; white-space:nowrap; }
    .lead-status.stock { background:var(--accent-soft); color:var(--accent-hover); border:1px solid var(--accent-border); }
    .lead-status.custom { background:var(--warn-soft); color:var(--warn); border:1px solid var(--warn-border); }
    .lead-mol-box { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:10px 12px; display:flex; align-items:center; justify-content:center; height:152px; }
    .lead-mol-box img { max-width:100%; max-height:132px; width:auto; height:auto; display:block; }
    .lead-plain { background:var(--surface); border:1px solid var(--border); border-left:3px solid var(--accent); border-radius:10px; padding:13px 15px; display:flex; flex-direction:column; gap:7px; font-size:13.5px; line-height:1.55; color:var(--text-2); }
    .lead-plain p { margin:0; }
    .lead-plain strong { color:var(--text); }
    .lead-kpi-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:10px; }
    .lead-kpi { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:10px 12px; min-width:0; }
    .lead-kpi-k { font-family:var(--mono); font-size:11px; font-weight:600; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); }
    .lead-kpi-v { font-family:var(--mono); font-size:14.5px; font-weight:700; color:var(--text); margin-top:4px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
    .lead-kpi-v.ok { color:var(--accent-dark); }
    .lead-kpi-v.warn { color:var(--warn); }
    .lead-kpi-s { font-size:12px; color:var(--muted); margin-top:3px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
    .lead-summary { display:flex; flex-direction:column; gap:6px; font-size:14.5px; line-height:1.5; color:var(--text-2); }
    .lead-summary strong { color:var(--text); font-weight:600; }
    .lead-actions { display:flex; gap:8px; flex-wrap:wrap; align-items:center; padding-top:10px; border-top:1px solid var(--border); }
    .lab-neg-grid { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:10px; }
    .lab-neg-item { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px 14px; text-decoration:none; color:var(--text); display:flex; flex-direction:column; gap:4px; font-size:13.5px; line-height:1.45; }
    .lab-neg-item:hover { border-color:var(--border-strong); }
    .lab-neg-item span { color:var(--text-2); }

    .pack-grid { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:16px; }
    .pack-card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 22px; display:flex; flex-direction:column; justify-content:space-between; gap:12px; }
    .pack-card.lab-ready { border-color:var(--accent-border); }
    .pack-head { display:flex; justify-content:space-between; align-items:flex-start; gap:8px; }
    .pack-head strong { font-family:var(--serif); font-size:21px; font-weight:500; color:var(--text); }
    .pack-sub { font-size:13px; color:var(--muted); margin-top:2px; line-height:1.35; }
    .pack-badges { display:flex; flex-direction:column; align-items:flex-end; gap:4px; flex-shrink:0; }
    .pack-rel { font-family:var(--mono); font-size:11.5px; color:var(--muted); white-space:nowrap; }
    .pack-meta { font-size:14px; color:var(--text-2); line-height:1.5; }
    .pack-proto { font-size:13.5px; color:var(--muted); background:var(--surface); border:1px solid var(--border); border-radius:9px; padding:9px 12px; }

    .auroc-cell { display:flex; flex-direction:column; gap:6px; min-width:140px; }
    .auroc-bar { position:relative; height:7px; width:100%; max-width:150px; border-radius:999px; background:var(--surface-alt); border:1px solid var(--border); overflow:visible; }
    .auroc-fill { height:100%; border-radius:999px; background:var(--accent); }
    .auroc-fill.bad { background:#DC2626; }
    .auroc-tick { position:absolute; left:40%; top:-2px; bottom:-2px; width:1.5px; background:var(--text); opacity:.55; }

    .two-col { display:grid; grid-template-columns:1fr 1fr; gap:18px; }
    .bib-pre { background:#111827; color:#E5E7EB; font-family:var(--mono); font-size:12.5px; line-height:1.55; padding:14px 16px; border-radius:10px; overflow-x:auto; margin:12px 0; }

    /* Observatory (3D Explorer) */
    .autobal-bar { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px 14px; background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:11px 16px; margin-bottom:16px; font-size:13.5px; color:var(--text-2); }
    .autobal-pill { display:inline-flex; align-items:center; gap:6px; font-family:var(--mono); font-size:12px; font-weight:600; padding:3px 10px; border-radius:999px; background:var(--accent-soft); border:1px solid var(--accent-border); color:var(--accent-dark); }
    .tabs { display:flex; gap:8px; margin-bottom:16px; flex-wrap:wrap; }
    .tab { background:var(--card); border:1px solid var(--border); color:var(--text-2); padding:8px 14px; border-radius:9px; cursor:pointer; font-weight:600; font-size:13.5px; transition:border-color .15s, background .15s; }
    .tab:hover { border-color:var(--border-strong); background:var(--surface-alt); }
    .tab.active { border-color:var(--accent-dark); background:var(--accent-soft); color:var(--accent-hover); }
    .grid { display:grid; grid-template-columns: 1.1fr 0.9fr; gap:20px; align-items:start; }
    .viewer-panel { position:sticky; top:76px; scroll-margin-top:80px; }
    .rationale { color:var(--text-2); font-size:14.5px; line-height:1.55; margin-bottom:12px; }
    .badges { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }
    .filter-bar { display:flex; flex-wrap:wrap; gap:8px; align-items:center; justify-content:space-between; margin-bottom:12px; }
    .filter-chips { display:flex; gap:6px; flex-wrap:wrap; }
    .f-chip { background:var(--surface-alt); border:1px solid var(--border); color:var(--text-2); border-radius:8px; padding:6px 11px; font-size:13px; font-weight:600; cursor:pointer; }
    .f-chip.active { background:var(--text); border-color:var(--text); color:#FFFFFF; }
    .f-count { opacity:.8; font-size:12px; margin-left:3px; font-variant-numeric:tabular-nums; }
    .search-input { background:var(--surface); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:7px 11px; font-size:13.5px; min-width:215px; flex:0 1 250px; }
    .search-input:focus { outline:none; border-color:var(--accent); background:var(--card); }
    .table-wrap { max-height:520px; overflow-y:auto; overflow-x:hidden; border:1px solid var(--border); border-radius:10px; background:var(--card); }
    .table-wrap table { width:100%; table-layout:fixed; border-collapse:collapse; font-size:14px; }
    .table-wrap thead th { position:sticky; top:0; background:var(--surface); z-index:2; border-bottom:1px solid var(--border-strong); padding:10px 10px; font-size:11.5px; white-space:nowrap; }
    .table-wrap th.col-mol { width:34%; }
    .table-wrap th.col-score { width:15%; }
    .table-wrap th.col-status { width:51%; }
    .table-wrap tbody td { padding:10px 10px; border-bottom:1px solid var(--border); vertical-align:middle; }
    .mol-name { font-weight:700; white-space:normal; overflow-wrap:anywhere; line-height:1.3; display:block; color:var(--text); font-size:14.5px; }
    .mol-sub { display:block; color:var(--muted); font-size:12.5px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:100%; margin-top:2px; }
    .status-cell { display:flex; flex-wrap:wrap; gap:5px; align-items:center; }
    .table-footer { display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; margin-top:12px; font-size:13px; color:var(--muted); }
    .pager { display:flex; gap:8px; align-items:center; }
    .pager-btn { background:var(--card); border:1px solid var(--border-strong); color:var(--text-2); border-radius:7px; padding:5px 11px; font-size:12.5px; font-weight:600; cursor:pointer; }
    .pager-btn:hover:not(:disabled) { border-color:var(--accent); background:var(--accent-soft); color:var(--accent-dark); }
    .pager-btn:disabled { opacity:.4; cursor:not-allowed; }
    #viewer3d { width:100%; height:460px; position:relative; border-radius:12px; overflow:hidden; border:1px solid var(--border); background:#F3F7F6; }
    .pose-meta { margin-top:14px; font-size:14px; color:var(--text-2); line-height:1.55; }
    .pose-legend { display:flex; flex-wrap:wrap; align-items:center; gap:12px; font-size:12.5px; color:var(--muted); margin-bottom:10px; padding-bottom:10px; border-bottom:1px solid var(--border); }
    .leg-item { display:inline-flex; align-items:center; gap:6px; }
    .leg-dot { width:9px; height:9px; border-radius:50%; display:inline-block; flex-shrink:0; }
    .pose-title-row { display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:10px; }
    .pose-title-row strong { font-family:var(--serif); font-size:21px; font-weight:500; color:var(--text); }
    .pose-cards { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:8px; margin:10px 0 12px; }
    .pose-card { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:10px 12px; }
    .pose-card.ok { background:var(--accent-soft); border-color:var(--accent-border); }
    .pose-card.warn { background:var(--warn-soft); border-color:var(--warn-border); }
    .pose-card.bad { background:var(--bad-soft); border-color:var(--bad-border); }
    .pose-card-k { font-family:var(--mono); font-size:11px; text-transform:uppercase; letter-spacing:0.03em; color:var(--muted); font-weight:600; }
    .pose-card-v { font-size:14px; font-weight:700; color:var(--text); margin-top:3px; line-height:1.25; }
    .pose-card-sub { font-family:var(--mono); font-size:12px; color:var(--text-2); margin-top:4px; }
    .pose-summary-box { font-size:14px; line-height:1.58; color:var(--text); background:var(--accent-soft); border:1px solid var(--accent-border); border-radius:10px; padding:12px 14px; margin-bottom:10px; }
    .pose-summary-box.warn { background:var(--warn-soft); border-color:var(--warn-border); }
    .pose-summary-box.bad { background:var(--bad-soft); border-color:var(--bad-border); }
    .pose-audit-box, .pose-lab-box { font-size:13.5px; line-height:1.5; color:var(--text-2); background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:10px 12px; margin-bottom:10px; }
    .pose-lab-head { display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:4px; }
    .pose-lab-links { display:flex; gap:12px; flex-wrap:wrap; margin-top:6px; font-weight:600; }
    .pose-lab-links a { color:var(--accent-dark); text-decoration:none; }
    .pose-actions { display:flex; gap:8px; flex-wrap:wrap; margin:10px 0 6px; }

    /* Method & Join Pages */
    .funnel-grid { display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:12px; margin-bottom:24px; }
    .funnel-step { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px 15px; display:flex; flex-direction:column; gap:6px; }
    .funnel-num { font-family:var(--mono); font-size:11.5px; font-weight:700; color:var(--accent-dark); text-transform:uppercase; letter-spacing:0.04em; }
    .funnel-step strong { font-size:15px; color:var(--text); line-height:1.3; }
    .funnel-step span { font-size:13.5px; color:var(--text-2); line-height:1.45; }
    .callout-emerald { background:var(--accent-soft); border:1px solid var(--accent-border); border-radius:14px; padding:18px 22px; margin-bottom:28px; color:var(--accent-hover); font-size:15.5px; line-height:1.6; }
    .callout-emerald strong { color:var(--accent-hover); }

    .join-card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:26px 28px; margin-bottom:24px; box-shadow:0 4px 20px rgba(17,24,39,.035); }
    .join-intro { font-size:14.5px; color:var(--text-2); margin:0 0 12px; line-height:1.5; }
    .join-preset-row { display:flex; flex-wrap:wrap; align-items:center; gap:8px 10px; margin-top:14px; padding-top:14px; border-top:1px solid var(--border); }
    .join-preset-label { font-size:13px; font-weight:600; color:var(--muted); margin-right:2px; }
    .res-chip { background:var(--surface); border:1px solid var(--border-strong); color:var(--text-2); border-radius:999px; padding:6px 13px; font-size:13px; font-weight:600; cursor:pointer; transition:all .12s; white-space:nowrap; }
    .res-chip:hover { border-color:var(--accent); color:var(--accent-dark); }
    .res-chip.active { background:var(--accent-soft); border-color:var(--accent-dark); color:var(--accent-hover); }
    .join-foot { display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-top:12px; }
    .adv-toggle { background:transparent; border:0; color:var(--muted); font-size:13.5px; font-weight:600; cursor:pointer; padding:5px 10px; border-radius:8px; }
    .adv-toggle:hover { color:var(--text); background:var(--surface-alt); }
    .join-options { display:none; flex-wrap:wrap; align-items:center; gap:12px; margin-top:14px; padding-top:14px; border-top:1px solid var(--border); }
    .join-options.open { display:flex; }
    .handle-input { background:var(--surface); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:8px 12px; font-size:14px; min-width:210px; flex:0 1 260px; }
    .handle-input:focus { outline:none; border-color:var(--accent); background:var(--card); }
    .opt-select { background:var(--surface); border:1px solid var(--border-strong); color:var(--text); border-radius:8px; padding:7px 11px; font-size:13.5px; font-weight:600; cursor:pointer; }
    .os-switch { background:none; border:0; color:var(--accent-dark); cursor:pointer; font-size:13.5px; font-weight:600; padding:0; text-decoration:underline; }
    .reassure-3 { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:16px; margin-bottom:24px; }
    .trust-strip { font-size:13.5px; color:var(--muted); background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:12px 16px; margin:0 0 32px; line-height:1.55; }
    .reassure-card { background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:18px 20px; }
    .reassure-card h3 { margin:0 0 6px; font-size:16px; font-weight:700; color:var(--text); }
    .reassure-card p { margin:0; font-size:14.5px; color:var(--text-2); line-height:1.55; }

    .cta-box { background:var(--surface); border:1px solid var(--border-strong); border-radius:14px; padding:22px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; margin-top:28px; }

    /* Modal */
    .modal-backdrop { position:fixed; inset:0; background:rgba(17,24,39,.55); backdrop-filter:blur(4px); display:none; align-items:center; justify-content:center; padding:20px; z-index:999; }
    .modal-backdrop.open { display:flex; }
    .modal-card { background:var(--card); border:1px solid var(--border-strong); border-radius:16px; max-width:860px; width:100%; max-height:85vh; display:flex; flex-direction:column; box-shadow:0 24px 64px rgba(17,24,39,.22); }
    .modal-head { padding:16px 22px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; gap:10px; }
    .modal-close { background:var(--surface-alt); border:1px solid var(--border); color:var(--text); border-radius:8px; padding:5px 11px; font-size:14px; cursor:pointer; }
    .modal-close:hover { background:var(--border); }
    .modal-body { padding:22px 26px; overflow-y:auto; font-size:14.5px; line-height:1.65; color:var(--text-2); }
    .modal-body h1, .modal-body h2, .modal-body h3 { color:var(--text); font-family:var(--serif); margin:16px 0 8px; }
    .modal-body hr { border:0; border-top:1px solid var(--border); margin:14px 0; }
    .modal-body ul { padding-left:20px; margin:6px 0; }
    .modal-body a { color:var(--accent-dark); }

    /* Footer */
    .site-footer { margin-top:44px; padding-top:22px; border-top:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; font-size:13.5px; color:var(--muted); }
    .footer-links { display:flex; flex-wrap:wrap; gap:18px; align-items:center; }
    .footer-links a { color:var(--text-2); text-decoration:none; font-weight:500; }
    .footer-links a:hover { color:var(--accent-dark); text-decoration:underline; }

    @media (max-width: 1024px) {
      .grid { grid-template-columns:1fr; }
      .viewer-panel { position:static; }
      .pack-grid { grid-template-columns:repeat(2, minmax(0, 1fr)); }
      .funnel-grid { grid-template-columns:repeat(2, minmax(0, 1fr)); }
      .pipe-grid { grid-template-columns:repeat(2, minmax(0, 1fr)); }
      .bench-snap-list { grid-template-columns:repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 900px) {
      .nav-links { display:none; }
      .mobile-nav { display:flex; }
      .campaigns-3, .lab-grid, .two-col, .reassure-3, .target-grid { grid-template-columns:1fr; }
      .kpi-strip { grid-template-columns:repeat(2, minmax(0, 1fr)); }
      .kpi-cell { border-bottom:1px solid var(--border); }
    }
    @media (max-width: 720px) {
      .nav-inner { padding:10px 14px; }
      .wrap, .wrap-wide { padding:18px 14px 44px; }
      .col-hide-md { display:none; }
      .hero-cmd-bar { flex-direction:column; }
      .cmd-mode-slot { border-right:0; border-bottom:1px solid var(--border); }
      .hero-cmd-btn { width:100%; min-height:44px; }
      .lead-kpi-grid { grid-template-columns:repeat(2, minmax(0, 1fr)); }
      .pack-grid, .funnel-grid, .lab-neg-grid, .pose-cards, .pipe-grid, .bench-snap-list, .tstatus-grid { grid-template-columns:1fr; }
      .kpi-num, .pipe-num { font-size:28px; }
      #viewer3d { height:320px; }
      th, td { padding:10px 10px; font-size:13.5px; }
      .h-scroll table { min-width:640px; }
      #purchasableTableWrap td:first-child { white-space:nowrap; }
      #purchasableTableWrap td:nth-child(2) { min-width:170px; }
      #purchasableTableWrap td:nth-child(3) { min-width:190px; }
      #ledgerTableWrap td:first-child, #ledgerTableWrap td:nth-child(2) { min-width:120px; }
    }"""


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
    navTargets: "Targets",
    navResults: "Candidates",
    navMethod: "Method",
    navContribute: "Contribute",
    navAbout: "About",
    footerTag: "Open-source computational & AI longevity lab",
    updatedPrefix: "Updated: ",
    copied: "Copied ✓",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 AI Audit Dossier",
    btnSharePose: "🔗 Share 3D Pose"
  },
  fr: {
    navHome: "Accueil",
    navTargets: "Cibles",
    navResults: "Candidats",
    navMethod: "Méthode",
    navContribute: "Contribuer",
    navAbout: "À propos",
    footerTag: "Laboratoire ouvert de chimie computationnelle & IA",
    updatedPrefix: "Mis à jour : ",
    copied: "Copié ✓",
    btnDossier: "📄 Dossier",
    btnReadDossier: "📄 Dossier d'audit IA",
    btnSharePose: "🔗 Partager pose 3D"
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
      .replace(/\/(?:index|observatory|results|method|wetlab|join)\.html$/, "")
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
      if (typeof renderSummaryStats === "function") renderSummaryStats();
    }
  } catch (_e) {}
}

function mergeContributorsData(lastLb) {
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
  if (lastLb && Array.isArray(lastLb.leaderboard)) {
    for (const row of lastLb.leaderboard) {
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
  return Array.from(merged.values()).sort((a, b) => {
    if (a.active !== b.active) return a.active ? -1 : 1;
    if ((b.points || 0) !== (a.points || 0)) return (b.points || 0) - (a.points || 0);
    return (b.docked_count || 0) - (a.docked_count || 0);
  });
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
  document.getElementById("dossierTitle").textContent = `AI Audit Dossier — ${molId}`;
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
        '\n  <script>if(/[?&](target|mol)=/.test(location.search))location.replace("targets.html"+location.search);</script>'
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
        "OpenAgingLab — Open Drug Repurposing Atlas for Healthy Aging",
        "Open-source 3D physics simulations and AI checks screening thousands of existing human drugs against aging.",
        "https://openaginglab.org/",
        og_type="website",
        need_3dmol=False,
        redirect_query=True,
    )
    return head + "\n<body>\n" + _render_nav("home") + r"""
  <div class="wrap">
    <div class="live-panel" id="liveNodesPanel">
      <div class="live-panel-head">
        <strong style="font-size:15px" data-i18n="liveHead">Active contributors (last 20 min)</strong>
        <span class="sub" id="livePanelSummary"></span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th data-i18n="colContrib">Contributor</th>
              <th data-i18n="colMode">Mode</th>
              <th class="col-hide-md" data-i18n="colMachine">Machine / Model</th>
              <th data-i18n="colWork">Active target</th>
              <th class="col-hide-md" data-i18n="colSession">Session</th>
              <th data-i18n="colLastSeen">Last seen</th>
            </tr>
          </thead>
          <tbody id="liveNodesBody"></tbody>
        </table>
      </div>
    </div>

    <section class="hero-home">
      <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()" data-i18n-title="livePillTitle" title="View active contributors">
        <span class="live-dot idle" id="liveDot"></span>
        <span id="livePillText">Connecting…</span>
      </button>
      <h1 data-i18n-html="heroTitleHtml">Open drug repurposing for <em>healthy aging.</em></h1>
      <p class="hero-sub" data-i18n="heroSub">We screen 9,500 existing drugs and supplements to find the best anti-aging candidates to test in the lab.</p>

      <div class="hero-cta-row">
        <a class="btn-primary" href="results.html" data-i18n="heroLabsBtn">Explore candidates &amp; dossiers →</a>
        <a class="btn-secondary" href="join.html" data-i18n="heroJoinBtn">Lend a PC or AI agent</a>
      </div>
    </section>

    <div class="mission-card" id="summaryStats"></div>

    <section class="sec-block">
      <div class="sec-head" style="margin-bottom:6px">
        <h2 class="sec-title" data-i18n="secTargets">Progress across our aging targets</h2>
        <a class="sec-link" href="targets.html#matrix" data-i18n="allBenchLink">All targets &amp; reliability →</a>
      </div>
      <p style="margin:0 0 16px;font-size:14.5px;color:var(--text-2)" data-i18n="secTargetsSub">The 8 aging-related biological proteins currently targeted by our simulations.</p>
      <div class="target-grid" id="targetsProgressGrid"></div>
    </section>

    <section class="sec-block">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="secBench">Top candidates for lab testing</h2>
        <a class="sec-link" href="results.html" data-i18n="allLeadsLink">All candidates, catalog compounds &amp; Lab Packs →</a>
      </div>
      <div class="bench-snap-list" id="benchSnapGrid"></div>
    </section>

    <section class="sec-block" style="margin-bottom:18px">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="secContrib">Top contributors</h2>
        <a class="sec-link" href="join.html" data-i18n="fullLbLink">Full leaderboard &amp; Join →</a>
      </div>
      <div class="tbl-card">
        <div class="h-scroll">
          <table>
            <thead>
              <tr>
                <th style="width:52px">#</th>
                <th data-i18n="colContrib">Contributor</th>
                <th data-i18n="colMode">Mode</th>
                <th data-i18n="colContribs">Contributions (CPU · GPU · AI)</th>
                <th data-i18n="colPoints">Points</th>
              </tr>
            </thead>
            <tbody id="leaderboardBody"></tbody>
          </table>
        </div>
        <div class="tbl-foot">
          <span id="lbSummary"></span>
          <button type="button" class="btn-mini" id="lbMoreBtn" onclick="toggleHomeLbMore()" style="display:none" data-i18n="lbMore">Show top 15 ↓</button>
        </div>
      </div>
    </section>

""" + _render_footer() + r"""
  </div>

<script>
""" + _COMMON_JS + r"""
let lastLeaderboard = null;
let lastLiveStatus = null;
let lbLimit = 5;

const I18N = mergeI18n({
  en: {
    livePillTitle: "View active contributors",
    liveHead: "Active contributors (last 20 min)",
    colContrib: "Contributor",
    colMode: "Mode",
    colMachine: "Machine / Model",
    colWork: "Active target",
    colSession: "Session",
    colLastSeen: "Last seen",
    colContribs: "Contributions (CPU · GPU · AI)",
    colPoints: "Points",
    heroTitleHtml: "Open drug repurposing for <em>healthy aging.</em>",
    heroSub: "We screen 9,500 existing drugs and supplements to find the best anti-aging candidates to test in the lab.",
    heroLabsBtn: "Explore candidates & dossiers →",
    heroJoinBtn: "Lend a PC or AI agent",
    secTargets: "Progress across our aging targets",
    secTargetsSub: "The 8 aging-related biological proteins currently targeted by our simulations.",
    allBenchLink: "All targets & reliability →",
    viewLeadPack: "View candidate & files →",
    secBench: "Top candidates right now",
    allLeadsLink: "All candidates, catalog compounds & Lab Packs →",
    secContrib: "Top contributors",
    fullLbLink: "Full leaderboard & Join →",
    lbMore: "Show top 15 ↓",
    lbLess: "Show top 5 ↑",
    lbEmptyRow: "No contributors recorded yet.",
    deskOffline: "Server offline",
    deskUnavail: "Live status unavailable",
    zeroActivePill: "Open network · Ready for your PC or AI agent",
    zeroActiveSub: "No contributor seen in the last 20 minutes",
    zeroActiveRow: "No active PC or AI agent right now. Open Contribute to join."
  },
  fr: {
    livePillTitle: "Voir les contributeurs actifs",
    liveHead: "Contributeurs actifs (20 dernières min)",
    colContrib: "Contributeur",
    colMode: "Mode",
    colMachine: "Machine / Modèle",
    colWork: "Cible en cours",
    colSession: "Session",
    colLastSeen: "Dernier signal",
    colContribs: "Contributions (CPU · GPU · IA)",
    colPoints: "Points",
    heroTitleHtml: "Repositionnement ouvert contre le <em>vieillissement.</em>",
    heroSub: "On passe au crible 9 500 médicaments et compléments existants pour trouver les meilleurs candidats anti-âge à tester en labo.",
    heroLabsBtn: "Voir les candidats & dossiers →",
    heroJoinBtn: "Prêter un PC ou un agent IA",
    secTargets: "Progression sur nos cibles du vieillissement",
    secTargetsSub: "Les 8 protéines impliquées dans le vieillissement actuellement ciblées par nos simulations.",
    allBenchLink: "Toutes les cibles & fiabilité →",
    viewLeadPack: "Voir candidat & dossier →",
    secBench: "Meilleurs candidats du moment",
    allLeadsLink: "Tous les candidats, molécules achetables & dossiers →",
    secContrib: "Meilleurs contributeurs",
    fullLbLink: "Classement complet & Rejoindre →",
    lbMore: "Afficher le top 15 ↓",
    lbLess: "Réduire au top 5 ↑",
    lbEmptyRow: "Aucun contributeur enregistré pour l'instant.",
    deskOffline: "Serveur hors-ligne",
    deskUnavail: "Statut en direct indisponible",
    zeroActivePill: "Réseau ouvert · Prêt pour votre PC ou agent IA",
    zeroActiveSub: "Aucun contributeur détecté ces 20 dernières minutes",
    zeroActiveRow: "Aucun PC ou agent actif en ce moment. Ouvrez Contribuer pour participer."
  }
});

function toggleLivePanel() {
  document.getElementById("liveNodesPanel")?.classList.toggle("open");
}

function toggleHomeLbMore() {
  lbLimit = (lbLimit === 5) ? 15 : 5;
  renderLeaderboard();
}

function renderLivePanel(st) {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  const tbody = document.getElementById("liveNodesBody");
  const summaryEl = document.getElementById("livePanelSummary");
  if (!dot || !pillText || !tbody || !summaryEl) return;
  const total = st.active_total || 0;
  const cores = st.total_cores || 0;
  const agents = st.active_agent || 0;
  const cpuNodes = st.active_cpu || 0;
  const gpuNodes = st.active_gpu || 0;
  if (total === 0) {
    dot.classList.add("idle");
    pillText.textContent = t("zeroActivePill");
    summaryEl.textContent = t("zeroActiveSub");
    tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">${escHtml(t("zeroActiveRow"))}</td></tr>`;
    return;
  }
  dot.classList.remove("idle");
  const fr = (activeLang === "fr");
  const parts = [];
  if (cpuNodes > 0) parts.push(fr ? `${cpuNodes} PC (${cores} cœurs)` : `${cpuNodes} PC (${cores} cores)`);
  if (gpuNodes > 0) parts.push(`${gpuNodes} GPU`);
  if (agents > 0) parts.push(fr ? `${agents} agent${agents > 1 ? 's' : ''} IA` : `${agents} AI agent${agents > 1 ? 's' : ''}`);
  if (!parts.length) parts.push(fr ? `${total} nœud(s) actif(s)` : `${total} active node(s)`);
  pillText.textContent = parts.join(" · ");
  summaryEl.textContent = fr
    ? `${cpuNodes} PC · ${gpuNodes} GPU · ${agents} Agent(s) IA · ${st.pending_submissions || 0} en attente`
    : `${cpuNodes} PC · ${gpuNodes} GPU · ${agents} AI Agent(s) · ${st.pending_submissions || 0} queued`;
  tbody.innerHTML = (st.nodes || []).map(n => {
    const mode = ["cpu", "agent", "gpu"].includes(n.mode) ? n.mode : "cpu";
    const machine = mode === "agent"
      ? [n.agent_tool || "AI Agent", n.model].filter(Boolean).join(" · ")
      : `${n.os || "-"} ${n.arch || ""} (${n.cores || 0} ${fr ? 'cœurs' : 'cores'})`.trim();
    const work = n.target_id || "-";
    return `<tr>
      <td>${formatContributorName(n.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(machine)}</td>
      <td><code>${escHtml(work)}</code></td>
      <td class="col-hide-md num">${(n.docked_count || 0).toLocaleString()}</td>
      <td style="color:var(--muted)">${formatAgo(n.last_seen_at)}</td>
    </tr>`;
  }).join("");
}

async function refreshLiveStatus() {
  const pillText = document.getElementById("livePillText");
  const dot = document.getElementById("liveDot");
  if (!OAD_DESK_URL || !OAD_DESK_KEY) {
    if (pillText) pillText.textContent = t("deskOffline");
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
    if (dot) dot.classList.add("idle");
    if (pillText) pillText.textContent = t("deskUnavail");
    renderLeaderboard();
  }
}

function renderSummaryStats() {
  if (!DATA) return;
  const el = document.getElementById("summaryStats");
  if (!el) return;
  const fr = (activeLang === "fr");
  const s = DATA.summary || {};
  const rep = s.repurposing_stats || DATA.repurposing || {};
  const byPh = rep.clinical_library_by_phase || {};
  const b2 = DATA.boltz2_summary || {};

  const libSize = Number(rep.clinical_library_size || 0);
  const otcCount = Number(byPh["OTC/Nutra"] || 0);
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const dockedDisplay = Math.max(s.total_docked || 0, deskDocked);
  const clinHits = Number(rep.clinical_unique_drugs || 0);
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const gpuTotal = Math.max(Number(s.total_gpu_validated || 0), deskGpu);
  const mdStableClin = Number(s.clinical_md_stable_total || 0);
  const step3Main = mdStableClin > 0 ? mdStableClin : gpuTotal;
  const readyCount = 1 + ((b2.promoted_finalists || []).length);
  const watchCount = (b2.watchlist || []).length;
  const boltzPassedCount = readyCount + watchCount;

  const goalTitle = fr
    ? "Objectif : trouver des médicaments prêts pour le labo"
    : "Goal: find existing drugs ready for lab testing";
  const goalSub = fr
    ? "En 5 étapes, du catalogue existant jusqu'aux candidats prêts à être testés en laboratoire."
    : "5 steps from existing medicines to candidates ready for experimental lab testing.";
  const readyLbl = fr
    ? `${readyCount > 1 ? "Prêts" : "Prêt"} pour le labo`
    : "Ready for lab testing";
  const readyLinkTxt = fr
    ? (readyCount > 1 ? "Voir les dossiers →" : "Voir le dossier →")
    : (readyCount > 1 ? "View dossiers →" : "View dossier →");

  el.innerHTML = `
    <div class="mission-head">
      <div>
        <div class="mission-goal">${escHtml(goalTitle)}</div>
        <div class="mission-sub">${escHtml(goalSub)}</div>
      </div>
    </div>
    <div class="pipe-grid">
      <div class="pipe-step">
        <div class="pipe-k">${fr ? "1 · Catalogue" : "1 · Library"}</div>
        <div class="pipe-num">${libSize.toLocaleString()}</div>
        <div class="pipe-lbl">${fr ? "Compléments & médicaments" : "OTC & human medicines"}</div>
        <div class="pipe-sub">${fr ? `Uniquement des molécules déjà testées chez l'humain (dont ${otcCount.toLocaleString()} en libre-service) pour éviter 10 ans de développement.` : `Only compounds already tested in humans (incl. ${otcCount.toLocaleString()} OTC) to skip a decade of early drug development.`}</div>
      </div>
      <div class="pipe-step">
        <div class="pipe-k">${fr ? "2 · Tri 3D" : "2 · 3D screen"}</div>
        <div class="pipe-num">${clinHits.toLocaleString()}</div>
        <div class="pipe-lbl">${fr ? "Bloquent une cible" : "Hit an aging target"}</div>
        <div class="pipe-sub">${fr ? `Nos PC vérifient en 3D si la molécule s'emboîte dans la protéine visée (${dockedDisplay.toLocaleString()} tests déjà effectués).` : `Volunteer PCs test in 3D whether each molecule fits the target protein pocket (${dockedDisplay.toLocaleString()} runs so far).`}</div>
      </div>
      <div class="pipe-step">
        <div class="pipe-k">${fr ? "3 · Stabilité 37 °C" : "3 · 37 °C stability"}</div>
        <div class="pipe-num">${step3Main.toLocaleString()}</div>
        <div class="pipe-lbl">${fr ? "Stables à 37 °C en eau" : "Stable in water at 37 °C"}</div>
        <div class="pipe-sub">${fr ? "Des simulations physiques sur GPU vérifient qu'elle reste bien accrochée dans l'eau à température du corps." : "GPU physics simulations check that it stays tightly bound in water at body temperature."}</div>
      </div>
      <div class="pipe-step">
        <div class="pipe-k">${fr ? "4 · Validation IA" : "4 · AI structure"}</div>
        <div class="pipe-num">${boltzPassedCount.toLocaleString()}</div>
        <div class="pipe-lbl">${fr ? "Confirmés par Boltz-2" : "Confirmed by Boltz-2"}</div>
        <div class="pipe-sub">${fr ? "Une IA structurelle indépendante recalcule le complexe en 3D pour écarter les faux positifs." : "An independent structural AI refolds the 3D complex from scratch to filter out false positives."}</div>
      </div>
      <div class="pipe-step final">
        <div class="pipe-k">${fr ? "5 · Prêts labo" : "5 · Lab ready"}</div>
        <div class="pipe-num">${readyCount}</div>
        <div class="pipe-lbl">${escHtml(readyLbl)}</div>
        <div class="pipe-sub">${fr ? "Après audit de sécurité et de dose, le dossier complet est ouvert aux laboratoires." : "After safety and dosing audits, the complete open dossier is ready for lab testing."}</div>
        <div class="pipe-cta"><a href="results.html#lab-ready">${escHtml(readyLinkTxt)}</a></div>
      </div>
    </div>
  `;
}

function renderCampaignLines() {
  if (!DATA) return;
  const grid = document.getElementById("targetsProgressGrid");
  if (!grid) return;
  const fr = (activeLang === "fr");
  const fmtPct = (p) => `${(Number(p) * 100).toFixed(1).replace(".", fr ? "," : ".")}${fr ? " %" : "%"}`;

  const ROLE_LABELS = {
    "15pgdh": ["Régénération musculaire", "Muscle regeneration"],
    "nlrp3": ["Inflammation chronique", "Chronic inflammation"],
    "cd38": ["Énergie cellulaire (NAD+)", "Cellular energy (NAD+)"],
    "hsd11b1": ["Stress cellulaire & cortisol", "Cellular cortisol stress"],
    "ephx2": ["Inflammation vasculaire", "Vascular inflammation"],
    "maob": ["Vieillissement cérébral", "Brain & neuronal aging"],
    "rock2": ["Fibrose & rigidité tissulaire", "Tissue fibrosis & stiffness"],
    "nnmt": ["Métabolisme & NAD+", "Metabolism & NAD+"]
  };

  const targets = (DATA.targets || []).filter(trg => trg.benchmark_passed);
  targets.sort((a, b) =>
    ((b.milestone_stage || 1) - (a.milestone_stage || 1))
    || ((b.boltz2_watchlist_count || 0) - (a.boltz2_watchlist_count || 0))
    || ((b.clinical_md_stable_count || 0) - (a.clinical_md_stable_count || 0))
    || ((b.clinical_hits_count || 0) - (a.clinical_hits_count || 0))
    || ((b.docked_count || 0) - (a.docked_count || 0))
  );

  const stageLabel = (st) => {
    if (st >= 5) return fr ? ["Prêt labo", "Étape 5/5", "ok"] : ["Lab ready", "Step 5/5", "ok"];
    if (st === 4) return fr ? ["Validation IA", "Étape 4/5", "audit-other"] : ["AI validation", "Step 4/5", "audit-other"];
    if (st === 3) return fr ? ["Tests 37 °C", "Étape 3/5", "hit"] : ["37 °C checks", "Step 3/5", "hit"];
    if (st === 2) return fr ? ["Tri 3D", "Étape 2/5", "neutral"] : ["3D screen", "Step 2/5", "neutral"];
    return fr ? ["Catalogue", "Étape 1/5", "neutral"] : ["Library", "Step 1/5", "neutral"];
  };

  grid.innerHTML = targets.map(trg => {
    const tid = trg.target_id;
    const rolePair = ROLE_LABELS[tid];
    const roleTitle = rolePair ? (fr ? rolePair[0] : rolePair[1]) : (trg.pillar || trg.name || tid);
    const geneTag = tid === "15pgdh" ? "15-PGDH" : (trg.gene || tid.toUpperCase());
    const stage = Math.max(1, Math.min(5, Number(trg.milestone_stage || 1)));
    const [badgeTxt, stepLabel, badgeCls] = stageLabel(stage);

    const segsHtml = [1, 2, 3, 4, 5].map(idx => {
      let cls = "mseg";
      if (idx < stage || (idx === stage && stage === 5)) cls = "mseg done";
      else if (idx === stage) cls = "mseg active";
      return `<div class="${cls}"></div>`;
    }).join("");

    const clinN = Number(trg.clinical_hits_count || 0);
    const mdN = Number(trg.clinical_md_stable_count || 0);
    const top = trg.top_clinical;
    let leadHtml = fr ? "Tri 3D en cours" : "3D screening in progress";
    let href = `targets.html?target=${encodeURIComponent(tid)}`;
    if (top && top.name) {
      if (top.boltz2_prob != null) {
        leadHtml = `${fr ? "Piste #1" : "Top lead"} : <strong>${escHtml(top.name)}</strong> · ${fmtPct(top.boltz2_prob)}`;
      } else if (mdN > 0) {
        leadHtml = `${fr ? "Piste #1" : "Top lead"} : <strong>${escHtml(top.name)}</strong> · ${fr ? `${mdN} stable${mdN > 1 ? "s" : ""} 37 °C` : `${mdN} stable at 37 °C`}`;
      } else if (clinN > 0) {
        leadHtml = `${fr ? "Piste #1" : "Top lead"} : <strong>${escHtml(top.name)}</strong> · ${fr ? `${clinN} candidat${clinN > 1 ? "s" : ""}` : `${clinN} clinical hit${clinN > 1 ? "s" : ""}`}`;
      }
      if (stage >= 5) href = "results.html#lab-ready";
      else if (top.id) href = `targets.html?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(top.id)}`;
    }

    return `
      <div class="tprog-card">
        <div class="camp-top">
          <h3 class="tprog-title"><span>${escHtml(roleTitle)}</span> <span class="tprog-gene">${escHtml(geneTag)}</span></h3>
          <span class="pill ${badgeCls}">${escHtml(badgeTxt)}</span>
        </div>
        <div class="mseg-bar" aria-label="${escHtml(stepLabel)}">${segsHtml}</div>
        <div class="tprog-foot">
          <span class="tprog-lead">${leadHtml}</span>
          <a class="camp-link" href="${escHtml(href)}">${stage >= 5 ? (fr ? "Dossier →" : "Dossier →") : (fr ? "Voir →" : "View →")}</a>
        </div>
      </div>
    `;
  }).join("");
}

function renderBenchSnap() {
  const el = document.getElementById("benchSnapGrid");
  if (!el || !DATA) return;
  const fr = (activeLang === "fr");
  const packs = {};
  (DATA.lab_packs || []).forEach(lp => { packs[lp.target_id] = lp; });
  const b2 = DATA.boltz2_summary || {};
  const fmtPct = (p) => `${(Number(p) * 100).toFixed(1).replace(".", fr ? "," : ".")}${fr ? " %" : "%"}`;

  const TARGET_STORY = {
    "15pgdh": ["Régénération musculaire", "Muscle regeneration", "15-PGDH (impliquée dans la perte musculaire)", "15-PGDH (linked to age-related muscle loss)"],
    "maob": ["Vieillissement cérébral", "Brain aging", "MAO-B (stress oxydatif du cerveau vieillissant)", "MAO-B (brain oxidative stress & aging)"],
    "nlrp3": ["Inflammation chronique", "Chronic inflammation", "NLRP3 (source d'inflammation chronique)", "NLRP3 (a key driver of chronic inflammation)"],
    "hsd11b1": ["Stress cellulaire & cortisol", "Cellular cortisol stress", "11β-HSD1 (excès local de cortisol)", "11β-HSD1 (local tissue cortisol excess)"],
    "ephx2": ["Inflammation vasculaire", "Vascular inflammation", "EPHX2 (protection vasculaire et cérébrale)", "EPHX2 (vascular and brain protection)"],
    "rock2": ["Fibrose & rigidité tissulaire", "Tissue fibrosis", "ROCK2 (rigidité des vaisseaux et fibrose)", "ROCK2 (vascular stiffening and fibrosis)"],
    "cd38": ["Énergie cellulaire (NAD+)", "Cellular energy (NAD+)", "CD38 (perte d'énergie cellulaire NAD+)", "CD38 (age-related NAD+ depletion)"],
    "nnmt": ["Métabolisme & NAD+", "Metabolism & NAD+", "NNMT (métabolisme musculaire et NAD+)", "NNMT (muscle metabolism and NAD+)"]
  };

  const describePhaseFr = (ph) => {
    const pl = String(ph || "").trim().toLowerCase();
    if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") return "Complément alimentaire déjà en libre-service";
    if (pl === "launched" || pl === "approved" || pl === "phase 4") return "Médicament déjà approuvé en pharmacie";
    if (pl === "phase 3" || pl === "phase 2/phase 3") return "Médicament déjà testé jusqu'en Phase 3 chez l'humain";
    if (pl) return `Médicament déjà testé chez l'humain (${ph})`;
    return "Molécule humaine existante";
  };

  const describePhaseEn = (ph) => {
    const pl = String(ph || "").trim().toLowerCase();
    if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") return "Accessible over-the-counter supplement";
    if (pl === "launched" || pl === "approved" || pl === "phase 4") return "Already approved prescription medicine";
    if (pl === "phase 3" || pl === "phase 2/phase 3") return "Drug already evaluated through Phase 3 human trials";
    if (pl) return `Human clinical-stage drug (${ph})`;
    return "Existing human compound";
  };

  const buildStory = (tid, phase, opts = {}) => {
    const ts = TARGET_STORY[tid] || [tid.toUpperCase(), tid.toUpperCase(), tid.toUpperCase(), tid.toUpperCase()];
    const tCue = fr ? ts[2] : ts[3];
    const intro = fr ? describePhaseFr(phase) : describePhaseEn(phase);

    if (opts.ready) {
      return fr
        ? `${intro}. Nos tests montrent qu'il s'emboîte solidement dans ${tCue}, reste stable dans l'eau à 37 °C et obtient 86,6 % de confirmation par l'IA Boltz-2. Son dossier complet est prêt pour un premier test en laboratoire.`
        : `${intro}. Our tests show strong binding to ${tCue}, stability in water at 37 °C, and 86.6% confirmation by Boltz-2 AI. Its full open dossier is ready for wet-lab validation.`;
    }
    const mdOk = Boolean(opts.md_ok);
    const audOk = Boolean(opts.aud_ok);
    const b2Prob = opts.p_bind != null ? fmtPct(opts.p_bind) : "";

    const proofs = [];
    if (fr) {
      proofs.push(`il s'emboîte bien dans ${tCue}`);
      if (mdOk) proofs.push("reste stable en simulation dans l'eau à 37 °C");
      if (b2Prob) proofs.push(`est confirmé à ${b2Prob} par l'IA Boltz-2`);
      if (audOk) proofs.push("a passé l'audit sécurité");
    } else {
      proofs.push(`it fits tightly into ${tCue}`);
      if (mdOk) proofs.push("holds steady in 37 °C water simulations");
      if (b2Prob) proofs.push(`is confirmed at ${b2Prob} by Boltz-2 AI`);
      if (audOk) proofs.push("cleared the safety audit");
    }
    const proofSentence = proofs.length === 1
      ? (fr ? `Nos calculs 3D montrent qu'${proofs[0]}.` : `Our 3D calculations show ${proofs[0]}.`)
      : (fr
        ? `Nos tests montrent qu'${proofs.slice(0, -1).join(", ")} et ${proofs[proofs.length - 1]}.`
        : `Our tests show ${proofs.slice(0, -1).join(", ")} and ${proofs[proofs.length - 1]}.`);

    let nextSentence = "";
    if (b2Prob) {
      nextSentence = fr
        ? "Dernière étape avant le labo : vérifier son dosage sur la durée et la sélectivité finale."
        : "Final step before the lab: long-run stability and dosing verification.";
    } else if (mdOk) {
      nextSentence = fr
        ? "Prochaine étape : le passer à la contre-vérification IA Boltz-2 avant un essai en laboratoire."
        : "Next step: run the independent Boltz-2 3D cross-check before lab testing.";
    } else {
      nextSentence = fr
        ? "Prochaine étape : vérifier sur GPU qu'il reste bien accroché dans l'eau à 37 °C."
        : "Next step: verify on GPU that it stays bound in water at 37 °C.";
    }
    return `${intro}. ${proofSentence} ${nextSentence}`;
  };

  const negSet = new Set(["15pgdh::filgotinib"]);
  [...(b2.negatives || []), ...(b2.safety_excluded || [])].forEach(x => {
    negSet.add(`${x.target_id}::${String(x.name || "").trim().toLowerCase()}`);
  });

  const targetTitle = (tid) => {
    const ts = TARGET_STORY[tid];
    const role = ts ? (fr ? ts[0] : ts[1]) : tid.toUpperCase();
    const gMap = { "15pgdh": "15-PGDH", "maob": "MAO-B", "hsd11b1": "11β-HSD1" };
    const g = gMap[tid] || tid.toUpperCase();
    return `${role} · ${g}`;
  };

  const items = [
    {
      tid: "15pgdh",
      molId: "15pgdh_BROAD_02565",
      name: "losmapimod",
      isReady: true,
      target: targetTitle("15pgdh"),
      story: buildStory("15pgdh", "Phase 3", { ready: true })
    }
  ];
  const seenKeys = new Set(["15pgdh::losmapimod"]);
  const usedTargets = new Set(["15pgdh"]);

  // Add Boltz-2 promoted + watchlist candidates first
  const b2Pool = [...(b2.promoted_finalists || []), ...(b2.watchlist || [])];
  for (const w of b2Pool) {
    if (items.length >= 6) break;
    const k = `${w.target_id}::${String(w.name || "").trim().toLowerCase()}`;
    if (seenKeys.has(k) || negSet.has(k)) continue;
    seenKeys.add(k);
    usedTargets.add(w.target_id);
    const mdOk = String(w.md_verdict || "").startsWith("STABLE");
    const audOk = w.audit_verdict === "PROMISING_NOVEL";
    items.push({
      tid: w.target_id,
      molId: w.id || "",
      name: w.name || w.mol_id,
      isReady: mdOk && audOk && Number(w.p_bind || 0) >= 0.70,
      target: targetTitle(w.target_id),
      story: buildStory(w.target_id, w.phase, {
        ready: mdOk && audOk && Number(w.p_bind || 0) >= 0.70,
        md_ok: mdOk,
        aud_ok: audOk,
        p_bind: w.p_bind
      })
    });
  }

  // Fill up to 6 using top clean clinical/OTC candidates (1 per distinct target first, then next strongest)
  if (items.length < 6) {
    const SNAP_PHASES = new Set(["otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4", "phase 3", "phase 2/phase 3", "phase 2", "phase 1/phase 2", "phase 1"]);
    const TIER0 = new Set(["otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"]);
    const pool = [];
    (DATA.targets || []).forEach(trg => {
      if (!trg.benchmark_passed) return;
      (trg.pearls || []).forEach(pr => {
        if (pr.audit_verdict === "REJECTED_CLINICAL_SAFETY") return;
        const pl = String(pr.phase || "").trim().toLowerCase();
        if (!SNAP_PHASES.has(pl)) return;
        const k = `${trg.target_id}::${String(pr.name || "").trim().toLowerCase()}`;
        if (seenKeys.has(k) || negSet.has(k)) return;
        const mdOk = String(pr.md_verdict || "").startsWith("STABLE");
        const audOk = pr.audit_verdict === "PROMISING_NOVEL";
        pool.push({
          tid: trg.target_id,
          molId: pr.id,
          name: pr.name || pr.mol_id,
          target: targetTitle(trg.target_id),
          story: buildStory(trg.target_id, pr.phase, { md_ok: mdOk, aud_ok: audOk }),
          _k: k,
          _aud: audOk ? 0 : 1,
          _md: mdOk ? 0 : 1,
          _tier: TIER0.has(pl) ? 0 : (pl.includes("phase 3") ? 1 : 2),
          _score: Number(pr.consensus_kcal ?? 0)
        });
      });
    });
    pool.sort((a, b) => (a._aud - b._aud) || (a._md - b._md) || (a._tier - b._tier) || (a._score - b._score));
    for (const row of pool) {
      if (items.length >= 6) break;
      if (!usedTargets.has(row.tid)) {
        usedTargets.add(row.tid);
        seenKeys.add(row._k);
        items.push(row);
      }
    }
    for (const row of pool) {
      if (items.length >= 6) break;
      if (!seenKeys.has(row._k)) {
        seenKeys.add(row._k);
        items.push(row);
      }
    }
  }

  el.innerHTML = items.slice(0, 6).map(it => {
    const detailHref = it.isReady
      ? "results.html#lab-ready"
      : (it.molId
        ? `targets.html?target=${encodeURIComponent(it.tid)}&mol=${encodeURIComponent(it.molId)}`
        : `targets.html?target=${encodeURIComponent(it.tid)}`);
    const detailLbl = it.isReady
      ? (fr ? "Voir le dossier →" : "View dossier →")
      : (fr ? "Voir la fiche →" : "View details →");
    return `
      <div class="bench-snap-card">
        <strong style="font-family:var(--serif);font-size:22px;font-weight:500">${escHtml(it.name)}</strong>
        <div class="sub-mini" style="margin:-4px 0 0;color:var(--accent-dark);font-weight:600">${escHtml(it.target)}</div>
        <p class="bench-snap-story">${escHtml(it.story)}</p>
        <div style="margin-top:auto;padding-top:6px">
          <a class="camp-link" href="${escHtml(detailHref)}">${escHtml(detailLbl)}</a>
        </div>
      </div>`;
  }).join("");
}

function renderLeaderboard() {
  const tbody = document.getElementById("leaderboardBody");
  const summaryEl = document.getElementById("lbSummary");
  const moreBtn = document.getElementById("lbMoreBtn");
  if (!tbody) return;
  const items = mergeContributorsData(lastLeaderboard);
  if (items.length === 0) {
    if (summaryEl) summaryEl.textContent = "";
    if (moreBtn) moreBtn.style.display = "none";
    tbody.innerHTML = `<tr><td colspan="5" style="color:var(--muted)">${escHtml(t("lbEmptyRow"))}</td></tr>`;
    return;
  }
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const fr = (activeLang === "fr");
  if (summaryEl) {
    summaryEl.textContent = fr
      ? `${items.length} contributeur(s) · ${deskDocked.toLocaleString()} simulations · ${deskGpu} validations 37 °C · ${deskAudits} audits IA`
      : `${items.length} contributor(s) · ${deskDocked.toLocaleString()} simulations · ${deskGpu} 37 °C runs · ${deskAudits} AI audits`;
  }
  if (moreBtn) {
    moreBtn.style.display = items.length > 5 ? "inline-flex" : "none";
    moreBtn.textContent = t(lbLimit > 5 ? "lbLess" : "lbMore");
  }
  tbody.innerHTML = items.slice(0, lbLimit).map((c, idx) => {
    const mode = ["cpu", "agent", "gpu"].includes(c.mode) ? c.mode : "cpu";
    const statusDot = `<span class="live-dot ${c.active ? '' : 'idle'}" style="display:inline-block;margin-right:7px"></span>`;
    const parts = [];
    if (c.docked_count > 0) parts.push(`${c.docked_count.toLocaleString()} sim`);
    const pTotal = Math.max(c.verified_subs || 0, c.pearls_desk || 0);
    if (pTotal > 0) parts.push(`${pTotal} ${fr ? 'perles' : 'hits'}`);
    if (c.gpu_md_count > 0) parts.push(`${c.gpu_md_count} GPU 37°C`);
    if (c.audits_count > 0) parts.push(`${c.audits_count} ${fr ? 'audits IA' : 'AI audits'}`);
    const contribStr = parts.length ? parts.join(" · ") : "0";
    return `<tr>
      <td class="num">${idx + 1}</td>
      <td>${statusDot}${formatContributorName(c.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td>${escHtml(contribStr)}</td>
      <td class="num"><strong>${(c.points || 0).toLocaleString()} pts</strong></td>
    </tr>`;
  }).join("");
}

function onLangChanged() {
  if (DATA) {
    renderSummaryStats();
    renderCampaignLines();
    renderBenchSnap();
    renderLeaderboard();
  }
  if (lastLiveStatus) renderLivePanel(lastLiveStatus);
}

function init() {
  applyStaticI18n();
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
  if (!DATA) return;
  renderSummaryStats();
  renderCampaignLines();
  renderBenchSnap();
  renderLeaderboard();
}

window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def _build_results_html() -> str:
    head = _render_head(
        "Candidates — OpenAgingLab",
        "Pre-wet-lab in silico aging-target candidates, catalog CAS compounds with Vina/Vinardo/LE scoring, 1-click PyMOL/SDF Lab Packs, and open Wet-Lab Ledger.",
        "https://openaginglab.org/results.html",
        og_type="article",
        need_3dmol=False,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("results") + r"""
  <main class="wrap">
    <section class="page-head">
      <div>
        <h1 data-i18n-html="resPageTitle">Top <em>candidates.</em></h1>
        <p class="page-lead" data-i18n="resPageLead">Existing drugs and compounds that cleared our computational filters — ready for bench testing, with open dossiers and lab files.</p>
      </div>
      <div class="sub-mini" id="updatedAt"></div>
    </section>

    <div class="jump-bar">
      <a class="jump-pill" href="#lab-ready" data-i18n="jLeads">Lab-ready</a>
      <a class="jump-pill" href="#buy-tomorrow" data-i18n="jStock">All shortlisted leads</a>
      <a class="jump-pill" href="#lab-packs" data-i18n="jPacks">Lab packs (.zip)</a>
      <a class="jump-pill" href="#wetlab" data-i18n="jLedger">Lab results</a>
    </div>

    <section class="sec-block" id="lab-ready">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="labReadyTitle">Candidates ready for lab testing</h2>
      </div>
      <div class="lab-grid" id="labReadyGrid"></div>
      <details class="ed-accordion" style="margin-top:18px" id="labNegDetails">
        <summary data-i18n="negSummary">Rejected leads &amp; documented negative controls</summary>
        <div class="ed-acc-body">
          <div class="lab-neg-grid" id="labNegGrid"></div>
        </div>
      </details>
    </section>

    <section class="sec-block" id="buy-tomorrow">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="stockTitle">All shortlisted candidates (by target)</h2>
        <span class="sub-mini" data-i18n="stockSub">Existing supplements and drugs passing 3D screening · searchable &amp; filterable</span>
      </div>
      <div id="repurposingMiniStrip" class="sub" style="margin:0 0 12px;font-size:13px"></div>
      <div class="tbl-card h-scroll" id="purchasableTableWrap"></div>
      <details class="ed-accordion" style="margin-top:14px;display:none" id="multitargetDetails">
        <summary id="multitargetSummary"></summary>
        <div class="ed-acc-body" id="multitargetTableWrap" style="padding:0"></div>
      </details>
    </section>

    <section class="sec-block" id="lab-packs">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="packsTitle">Downloadable Lab Packs (.zip)</h2>
        <span class="sub-mini" data-i18n="packsSub">3D structures, assay protocols, and raw files ready for PyMOL</span>
      </div>
      <div class="pack-grid" id="labPacksGrid"></div>
      <details class="ed-accordion" style="margin-top:14px;display:none" id="labPacksSparseDetails">
        <summary id="labPacksSparseSummary"></summary>
        <div class="ed-acc-body">
          <div class="pack-grid" id="labPacksSparseGrid"></div>
        </div>
      </details>
    </section>

    <section class="sec-block" id="wetlab" style="margin-bottom:16px">
      <div class="sec-head" id="wetlab-ledger">
        <h2 class="sec-title" data-i18n="ledgerTitle">Real-world lab test tracker</h2>
        <a class="btn-mini" href="mailto:contact@openaginglab.org?subject=OpenAgingLab%20Wet-Lab%20Readout" data-i18n="submitReadoutBtn">Share a lab result →</a>
      </div>
      <p class="sub" style="margin:0 0 14px" data-i18n="ledgerSub">Every bench test (active or inactive) is published here transparently for open co-authorship.</p>
      <div class="tbl-card h-scroll" id="ledgerTableWrap"></div>
    </section>

""" + _render_footer() + r"""
  </main>

""" + _render_dossier_modal() + r"""

<script>
""" + _COMMON_JS + r"""
const I18N = mergeI18n({
  en: {
    resPageTitle: "Top <em>candidates.</em>",
    resPageLead: "Existing drugs and compounds that cleared our computational filters — ready for bench testing, with open dossiers and lab files.",
    jLeads: "Lab-ready",
    jStock: "All shortlisted leads",
    jPacks: "Lab packs (.zip)",
    jLedger: "Lab results",
    labReadyTitle: "Candidates ready for lab testing",
    negSummary: "Rejected leads & documented negative controls",
    stockTitle: "All shortlisted candidates (by target)",
    stockSub: "Existing supplements and drugs passing 3D screening · searchable & filterable",
    packsTitle: "Downloadable Lab Packs (.zip)",
    packsSub: "3D structures, assay protocols, and raw files ready for PyMOL",
    ledgerTitle: "Real-world lab test tracker",
    submitReadoutBtn: "Share a lab result →",
    ledgerSub: "Every bench test (active or inactive) is published here transparently for open co-authorship."
  },
  fr: {
    resPageTitle: "Nos meilleurs <em>candidats.</em>",
    resPageLead: "Les médicaments et molécules existantes qui ont franchi nos filtres informatiques — prêts pour un premier test en laboratoire, avec leurs dossiers complets en libre accès.",
    jLeads: "Prêts pour le labo",
    jStock: "Toutes les pistes retenues",
    jPacks: "Dossiers labo (.zip)",
    jLedger: "Résultats en labo",
    labReadyTitle: "Candidats prêts pour un test en laboratoire",
    negSummary: "Pistes écartées & contrôles négatifs documentés",
    stockTitle: "Toutes nos pistes prometteuses (par cible)",
    stockSub: "Compléments et médicaments existants retenus après criblage 3D · filtrables et triables",
    packsTitle: "Dossiers à télécharger pour les laboratoires (.zip)",
    packsSub: "Structures 3D, protocoles de test et données brutes prêtes à ouvrir dans PyMOL",
    ledgerTitle: "Suivi des vrais tests en laboratoire",
    submitReadoutBtn: "Partager un résultat labo →",
    ledgerSub: "Chaque test réalisé en laboratoire (positif comme négatif) est publié ici en toute transparence."
  }
});

function renderLabReady() {
  const grid = document.getElementById("labReadyGrid");
  const negGrid = document.getElementById("labNegGrid");
  if (!grid || !negGrid || !DATA) return;
  const fr = (activeLang === "fr");

  const b2 = DATA.boltz2_summary || {};
  const promoted = Array.isArray(b2.promoted_finalists) ? b2.promoted_finalists : [];
  const watch = Array.isArray(b2.watchlist) ? b2.watchlist : [];
  const b2Safety = Array.isArray(b2.safety_excluded) ? b2.safety_excluded : [];
  const b2Negs = Array.isArray(b2.negatives) ? b2.negatives : [];

  function fmtPhaseB2(ph) {
    const pl = String(ph || "").trim().toLowerCase();
    if (fr && pl === "launched") return "Approuvé";
    if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") {
      return fr ? "Libre-service" : "OTC / Nutra";
    }
    return ph || "";
  }

  const LEAD_TARGET_LABELS = {
    "15pgdh": { fr: "Régénération musculaire · 15-PGDH", en: "Muscle regeneration · 15-PGDH" },
    "ephx2": { fr: "Inflammation vasculaire & cerveau · EPHX2", en: "Vascular & brain inflammation · EPHX2" },
    "hsd11b1": { fr: "Stress cellulaire & cortisol · HSD11B1", en: "Cellular stress & cortisol · HSD11B1" },
    "maob": { fr: "Vieillissement cérébral · MAO-B", en: "Brain aging · MAO-B" },
    "nlrp3": { fr: "Inflammation chronique · NLRP3", en: "Chronic inflammation · NLRP3" },
    "rock2": { fr: "Fibrose & rigidité tissulaire · ROCK2", en: "Tissue fibrosis & stiffness · ROCK2" },
    "cd38": { fr: "Énergie cellulaire (NAD+) · CD38", en: "Cellular energy (NAD+) · CD38" },
    "nnmt": { fr: "Métabolisme & NAD+ · NNMT", en: "Metabolism & NAD+ · NNMT" }
  };

  function buildLeadNarrative(p, enr, pr) {
    if (p.id === "15pgdh_BROAD_02565") {
      return fr
        ? `<p><strong>Ce que c'est :</strong> Médicament oral développé par GSK, déjà testé jusqu'en Phase 3 chez l'humain (notamment contre l'inflammation et certaines myopathies) avec un profil de tolérance clinique connu.</p>
           <p><strong>La cible visée :</strong> <strong>15-PGDH</strong>, une enzyme qui s'accumule avec l'âge et détruit la prostaglandine E2 (PGE2), freinant ainsi la régénération des fibres musculaires.</p>
           <p><strong>Nos résultats :</strong> Il a franchi tous nos filtres de sélection : solide accroche 3D (<code>-10,02 kcal/mol</code>), tenue stable dans l'eau à 37 °C sur 3 réplicats indépendants (<code>2,23 ± 0,12 Å</code>, 100 % de liaisons hydrogène sur la poche active, MM-GBSA <code>-44,9 kcal/mol</code>), confirmé par <strong>3 IA indépendantes</strong> (Boltz-2 <strong>86,6 %</strong>, <code>GNINA CNN 0,731</code> devant le témoin <code>SW033291</code>, <code>Chai-1 ipTM 0,94</code>) et sécurité propre (<code>hERG faible</code>, 0 alerte PAINS).</p>
           <p><strong>Si ça se confirmait chez l'humain :</strong> Bloquer <code>15-PGDH</code> a permis de restaurer la force et la masse musculaire chez des souris âgées (<em>Science</em>, 2021). Si cet effet était validé en labo puis en clinique, une petite molécule orale déjà testée en Phase 3 comme le losmapimod ouvrirait la piste d'un <strong>comprimé peu coûteux pour freiner la fonte musculaire liée à l'âge (sarcopénie)</strong> et préserver l'autonomie <em>(hypothèse pré-paillasse, non prouvée chez l'humain)</em>.</p>
           <p><strong>Prochaine étape labo :</strong> Vérifier son pouvoir d'inhibition réel (<code>IC50</code>) sur 15-PGDH recombinante face à la référence <code>SW033291</code>.</p>`
        : `<p><strong>What it is:</strong> Oral drug developed by GSK, already tested through Phase 3 human clinical trials with a well-characterized tolerability profile.</p>
           <p><strong>Aging target:</strong> <strong>15-PGDH</strong>, an enzyme that accumulates with age and degrades prostaglandin E2 (PGE2), impairing aged muscle regeneration.</p>
           <p><strong>Our results:</strong> Cleared every computational gate: strong 3D binding (<code>-10.02 kcal/mol</code>), stable retention across 3 explicit-water 37 °C replicates (<code>2.23 ± 0.12 Å</code>, 100% H-bond occupancy, MM-GBSA <code>-44.9 kcal/mol</code>), confirmed across <strong>3 independent AIs</strong> (Boltz-2 <strong>86.6%</strong>, <code>GNINA CNN 0.731</code> ahead of control <code>SW033291</code>, <code>Chai-1 ipTM 0.94</code>), and clean ADMET (<code>low hERG</code>, 0 PAINS alerts).</p>
           <p><strong>If confirmed in humans:</strong> Blocking <code>15-PGDH</code> restored muscle mass and strength in aged mice (<em>Science</em>, 2021). If validated in the lab and clinical trials, a Phase 3-tested oral small molecule like losmapimod could point toward a <strong>low-cost pill to slow age-related muscle loss (sarcopenia)</strong> and preserve physical autonomy <em>(pre-bench hypothesis, not proven in humans)</em>.</p>
           <p><strong>Next lab step:</strong> Run a primary benchtop IC50 assay on recombinant human 15-PGDH versus reference <code>SW033291</code>.</p>`;
    }
    if (p.id === "ephx2_BROAD_02802") {
      return fr
        ? `<p><strong>Ce que c'est :</strong> Médicament oral de Phase 3 développé par Merck et évalué pendant un an (<code>52 semaines</code>) chez <strong>1 661 adultes</strong> (<code>PMID:17011500</code>) : il a été bien toléré et arrêté uniquement parce qu'il ne faisait pas assez maigrir.</p>
           <p><strong>La cible visée :</strong> <strong>EPHX2 (sEH)</strong>, une enzyme qui dégrade les lipides anti-inflammatoires protecteurs des vaisseaux sanguins et du cerveau au cours du vieillissement.</p>
           <p><strong>Nos résultats :</strong> Il a validé nos 4 étapes de preuve : forte accroche 3D (<code>-11,01 kcal/mol</code>, <code>Vinardo -7,84</code>), stabilité confirmée sur 3 réplicats dans l'eau à 37 °C (<code>2,48 ± 0,44 Å</code>, ancré à <strong>95,7 %</strong> sur le résidu catalytique <code>TYR383</code>, MM-GBSA <code>-40,05 kcal/mol</code>), confirmé par <strong>3 IA indépendantes</strong> (Boltz-2 <strong>77,8 %</strong>, <code>GNINA CNN 0,959</code> devant le témoin <code>TPPU</code>, <code>Chai-1 0,78</code>) et profil sécurité propre (<code>hERG faible</code>, 0 alerte PAINS).</p>
           <p><strong>Si ça se confirmait chez l'humain :</strong> Bloquer <code>EPHX2</code> réduit la neuro-inflammation et protège les vaisseaux sanguins chez l'animal âgé (<em>PNAS</em>, 2020). Comme <code>MK-0557</code> est une petite molécule orale déjà tolérée pendant 1 an chez 1 661 adultes, une confirmation en laboratoire et en clinique ouvrirait la piste d'un <strong>traitement oral peu coûteux pour préserver la santé vasculaire et cognitive</strong> en vieillissant <em>(hypothèse pré-paillasse, non prouvée chez l'humain)</em>.</p>
           <p><strong>Prochaine étape labo :</strong> Mesurer l'inhibition sur enzyme recombinante <code>EPHX2</code>, à coupler avec un contre-test sur sa cible d'origine (<code>NPY5R</code>) pour vérifier la fenêtre de sélectivité.</p>`
        : `<p><strong>What it is:</strong> Oral Phase 3 drug developed by Merck and tested for 52 weeks across <strong>1,661 adults</strong> (<code>PMID:17011500</code>); well-tolerated chronically and discontinued only for modest weight-loss efficacy.</p>
           <p><strong>Aging target:</strong> <strong>EPHX2 (sEH)</strong>, an enzyme that degrades anti-inflammatory, vasoprotective and neuroprotective epoxyeicosatrienoic acids (EETs) during aging.</p>
           <p><strong>Our results:</strong> Cleared all 4 computational gates: strong 3D docking (<code>-11.01 kcal/mol</code>, <code>Vinardo -7.84</code>), stability across 3 explicit-water 37 °C replicates (<code>2.48 ± 0.44 Å</code>, <strong>95.7%</strong> H-bond occupancy on catalytic <code>TYR383</code>, MM-GBSA <code>-40.05 kcal/mol</code>), confirmed across <strong>3 independent AIs</strong> (Boltz-2 <strong>77.8%</strong>, <code>GNINA CNN 0.959</code> ahead of control <code>TPPU</code>, <code>Chai-1 0.78</code>), and clean ADMET (<code>low hERG</code>, 0 PAINS alerts).</p>
           <p><strong>If confirmed in humans:</strong> Inhibiting <code>EPHX2</code> reduces neuroinflammation and protects blood vessels in aged animal models (<em>PNAS</em>, 2020). Because <code>MK-0557</code> is an oral small molecule already tolerated for 1 year across 1,661 adults, lab and clinical validation could point toward a <strong>low-cost oral therapy to preserve vascular and cognitive health</strong> with age <em>(pre-bench hypothesis, not proven in humans)</em>.</p>
           <p><strong>Next lab step:</strong> Run a recombinant human sEH/EPHX2 bench IC50 assay alongside an <code>NPY5R</code> selectivity counter-screen.</p>`;
    }
    if (p.id === "ephx2_CHEMBL2107826") {
      return fr
        ? `<p><strong>Ce que c'est :</strong> Premier médicament <strong>déjà approuvé en pharmacie</strong> (<em>Gemtesa</em>, <code>75 mg/jour</code>) à franchir toutes nos étapes — comprimé oral quotidien bien toléré chez les seniors (et déjà étudié pour la résilience liée à l'âge dans l'essai clinique <code>VENTURA NCT06987383</code>), avec un pic sanguin libre mesuré chez l'humain (<code>~169 nM</code>).</p>
           <p><strong>La cible visée :</strong> <strong>EPHX2 (sEH)</strong>, une enzyme qui dégrade les lipides anti-inflammatoires protecteurs des vaisseaux sanguins et du cerveau avec l'âge.</p>
           <p><strong>Nos résultats :</strong> Très forte accroche 3D (<code>-11,62 kcal/mol</code>), tenue confirmée sur 3 réplicats dans l'eau à 37 °C (<code>2,23 ± 0,55 Å</code>, <strong>100 %</strong> de liaisons hydrogène sur le site catalytique <code>GLN384</code>/<code>ASP335</code>/<code>TYR383</code>, MM-GBSA <code>-38,45 kcal/mol</code>), confirmé par <strong>3 IA indépendantes</strong> (Boltz-2 <strong>72,8 %</strong>, <code>GNINA CNN 0,719</code> / <code>27 nM</code> prédit, <code>Chai-1 0,78</code>) et profil sécurité propre (<code>0</code> alerte PAINS/Lipinski, <code>ΔE -0,30 kcal/mol</code>).</p>
           <p><strong>Si ça se confirmait chez l'humain :</strong> Bloquer <code>EPHX2</code> protège les vaisseaux et réduit l'inflammation vasculaire chez l'animal âgé (<em>PNAS</em>, 2020). Comme le vibegron est déjà prescrit au quotidien chez les seniors, une confirmation en labo puis en clinique ouvrirait la piste d'un <strong>repositionnement très rapide pour la santé vasculaire</strong> <em>(hypothèse pré-paillasse, non prouvée chez l'humain)</em>.</p>
           <p><strong>Prochaine étape labo :</strong> Mesurer l'inhibition réelle (<code>IC50</code>) sur enzyme humaine <code>EPHX2</code> face à <code>TPPU</code> (avec suivi de sélectivité vis-à-vis de <code>β3-AR</code>) et, si confirmé, doser le ratio plasma <code>EET/DHET</code> dans l'essai en cours <code>VENTURA (NCT06987383)</code>.</p>`
        : `<p><strong>What it is:</strong> First <strong>already-approved daily pharmacy medicine</strong> (<em>Gemtesa</em>, <code>75 mg/day</code>) to clear all our gates — a daily oral tablet well tolerated in older adults (and already studied for healthy-aging resilience in clinical trial <code>VENTURA NCT06987383</code>), with a measured human unbound Cmax (<code>~169 nM</code>).</p>
           <p><strong>Aging target:</strong> <strong>EPHX2 (sEH)</strong>, an enzyme that degrades anti-inflammatory, vasoprotective epoxyeicosatrienoic acids (EETs) during aging.</p>
           <p><strong>Our results:</strong> Strong 3D docking (<code>-11.62 kcal/mol</code>), confirmed stability across 3 explicit-water 37 °C replicates (<code>2.23 ± 0.55 Å</code>, <strong>100%</strong> H-bond occupancy on catalytic <code>GLN384</code>/<code>ASP335</code>/<code>TYR383</code>, MM-GBSA <code>-38.45 kcal/mol</code>), confirmed across <strong>3 independent AIs</strong> (Boltz-2 <strong>72.8%</strong>, <code>GNINA CNN 0.719</code> / <code>27 nM</code> predicted, <code>Chai-1 0.78</code>), and clean ADMET (<code>low hERG</code>, <code>0</code> PAINS/Lipinski alerts, <code>ΔE -0.30 kcal/mol</code>).</p>
           <p><strong>If confirmed in humans:</strong> Inhibiting <code>EPHX2</code> protects blood vessels and reduces age-related vascular inflammation in animal models (<em>PNAS</em>, 2020). Because vibegron is already safely taken daily by older adults, lab and clinical validation could point toward a <strong>rapidly translatable oral therapy for vascular aging</strong> <em>(pre-bench hypothesis, not proven in humans)</em>.</p>
           <p><strong>Next lab step:</strong> Measure recombinant human <code>EPHX2</code> IC50 versus reference <code>TPPU</code> (tracking selectivity vs <code>β3-AR</code>) and, if confirmed, check the plasma <code>EET/DHET</code> ratio in the ongoing <code>VENTURA (NCT06987383)</code> aging trial.</p>`;
    }
    const tid = String(p.target_id || (p.id || "").split("_")[0] || "").toLowerCase();
    const tMeta = LEAD_TARGET_LABELS[tid];
    const tName = tMeta ? (fr ? tMeta.fr : tMeta.en) : tid.toUpperCase();
    const adm = (enr && enr.admet) ? enr.admet : {};
    const rmsdTxt = pr && pr.md_rmsd_mean_A != null ? `${pr.md_rmsd_mean_A} Å` : escHtml(p.mdTxt || "-");
    const boltzPct = p.p_bind != null ? `${(Number(p.p_bind) * 100).toFixed(1)} %` : escHtml(p.boltzChip || "");
    const hergTxt = adm.herg_risk || (fr ? "faible" : "low");
    const phLower = String(p.phase_txt || "").toLowerCase();
    const costNoteFr = phLower.includes("libre-service") || phLower.includes("otc")
      ? "un complément déjà accessible à bas coût en libre-service"
      : (phLower.includes("approuv") || phLower.includes("launched")
        ? "un médicament générique déjà commercialisé à faible coût"
        : "une petite molécule orale potentiellement fabricable à faible coût");
    const costNoteEn = phLower.includes("otc")
      ? "an already affordable over-the-counter supplement"
      : (phLower.includes("launched") || phLower.includes("approved")
        ? "an already approved low-cost generic drug"
        : "a potentially low-cost oral small molecule");
    return fr
      ? `<p><strong>Ce que c'est :</strong> Molécule existante (${escHtml(p.phase_txt || "-")}) issue du catalogue de repositionnement.</p>
         <p><strong>La cible visée :</strong> <strong>${escHtml(tName)}</strong>, un levier biologique documenté du vieillissement tissulaire.</p>
         <p><strong>Nos résultats :</strong> A validé les simulations dans l'eau à 37 °C (RMSD <code>${escHtml(rmsdTxt)}</code>), l'IA 3D Boltz-2 (<strong>${escHtml(boltzPct)}</strong>) et l'audit sécurité (<code>hERG ${escHtml(hergTxt)}</code>).</p>
         <p><strong>Si ça se confirmait chez l'humain :</strong> Si les tests sur enzyme puis chez l'humain confirmaient cet effet, cette piste offrirait ${costNoteFr} pour soutenir la santé fonctionnelle avec l'âge <em>(hypothèse pré-paillasse, non prouvée chez l'humain)</em>.</p>
         <p><strong>Prochaine étape labo :</strong> Dossier complet prêt pour mesure directe d'inhibition enzymatique (<code>IC50</code>).</p>`
      : `<p><strong>What it is:</strong> Existing compound (${escHtml(p.phase_txt || "-")}) from the repurposing catalog.</p>
         <p><strong>Aging target:</strong> <strong>${escHtml(tName)}</strong>, a documented biological driver of tissue aging.</p>
         <p><strong>Our results:</strong> Cleared 37 °C explicit-water MD (RMSD <code>${escHtml(rmsdTxt)}</code>), Boltz-2 AI (<strong>${escHtml(boltzPct)}</strong>), and safety audit (<code>hERG ${escHtml(hergTxt)}</code>).</p>
         <p><strong>If confirmed in humans:</strong> If bench and clinical trials confirmed this activity, it could provide ${costNoteEn} to support healthy aging <em>(pre-bench hypothesis, not proven in humans)</em>.</p>
         <p><strong>Next lab step:</strong> Bench-ready dossier prepared for primary biochemical IC50 validation.</p>`;
  }

  const leads = [
    {
      id: "15pgdh_BROAD_02565",
      target_id: "15pgdh",
      phase_txt: "Phase 3",
      p_bind: 0.866,
      kind: "stock",
      name: "losmapimod",
      target: fr ? "Régénération musculaire · 15-PGDH · Phase 3" : "Muscle regeneration · 15-PGDH · Phase 3",
      statusCls: "stock",
      statusLabel: fr ? "🟢 Catalogue labo" : "🟢 Vendor catalog",
      mdTxt: fr ? "5 ns · 2,51 Å (100%)" : "5 ns · 2.51 Å (100%)",
      boltzChip: "Boltz-2: 86.6% (ipTM 0.97)",
      sourcing: fr
        ? "Commercialisé par MedChemExpress, Ambeed, LGC Standards · CID 11552706."
        : "Available via MedChemExpress, Ambeed, LGC Standards · CID 11552706.",
      assay: fr
        ? "15-PGDH recombinante (PGE2 + NAD⁺ → NADH) vs <strong>SW033291</strong> (IC50 1,5 nM)."
        : "Recombinant 15-PGDH (PGE2 + NAD⁺ → NADH) vs <strong>SW033291</strong> (IC50 1.5 nM).",
      chem: "InChIKey: KKYABQBFGDZVNQ-UHFFFAOYSA-N",
      actions: [
        { label: fr ? "Fiche & 3D" : "Details & 3D", href: "targets.html?target=15pgdh&mol=15pgdh_BROAD_02565", ext: false },
        { label: fr ? "Fournisseurs ↗" : "Vendors ↗", href: "https://pubchem.ncbi.nlm.nih.gov/compound/11552706#section=Chemical-Vendors", ext: true }
      ]
    }
  ];

  promoted.forEach(it => {
    const rid = it.id || `${it.target_id}_${it.mol_id || it.name}`;
    if (leads.some(x => x.id === rid)) return;
    const tid = String(it.target_id || "").toLowerCase();
    const pPct = (Number(it.p_bind || 0) * 100).toFixed(1);
    const ipStr = it.ipTM != null ? Number(it.ipTM).toFixed(2) : "-";
    const rmsdTxt = it.md_rmsd_mean_A != null ? `${it.md_rmsd_mean_A} Å` : "MD";
    const phTxt = fmtPhaseB2(it.phase);
    const tLabelObj = LEAD_TARGET_LABELS[tid];
    const targetSub = tLabelObj
      ? `${fr ? tLabelObj.fr : tLabelObj.en} · ${phTxt}`
      : `${it.target_name || tid.toUpperCase()} · ${phTxt}`;
    const vList = Array.isArray(it.top_vendors) && it.top_vendors.length
      ? it.top_vendors.slice(0, 3).join(", ")
      : "";
    const acts = [];
    if (it.id) {
      acts.push({ label: fr ? "Fiche & 3D" : "Details & 3D", href: `targets.html?target=${encodeURIComponent(it.target_id)}&mol=${encodeURIComponent(it.id)}`, ext: false });
    }
    if (it.vendors_url) {
      acts.push({ label: fr ? "Fournisseurs ↗" : "Vendors ↗", href: it.vendors_url, ext: true });
    }
    let assayTxt = it.audit_reason || (fr ? `Repositionnement sur ${it.target_name || it.target_id}.` : `Repurposing candidate on ${it.target_name || it.target_id}.`);
    let sourcingTxt = vList
      ? `${fr ? "Commercialisé par" : "Available via"} ${vList}${it.pubchem_cid ? " · CID " + it.pubchem_cid : ""}.`
      : (it.pubchem_cid ? `PubChem CID ${it.pubchem_cid}.` : (fr ? "Référence clinique indexée PubChem." : "Clinical compound indexed on PubChem."));
    if (rid === "ephx2_BROAD_02802") {
      assayTxt = fr
        ? "sEH / EPHX2 recombinante (substrat fluorogène PHOME/CMNPC) vs <strong>TPPU</strong> + contre-criblage <strong>NPY5R</strong>."
        : "Recombinant human sEH/EPHX2 (PHOME/CMNPC fluorogenic assay) vs <strong>TPPU</strong> + <strong>NPY5R</strong> counter-screen.";
      sourcingTxt = fr
        ? "Commercialisé sur catalogue labo (PubChem / MedChemExpress) · CID 11491176."
        : "Available via lab vendors (PubChem / MedChemExpress) · CID 11491176.";
    }
    leads.push({
      id: rid,
      target_id: tid,
      phase_txt: phTxt,
      p_bind: it.p_bind,
      kind: it.in_stock ? "stock" : "synth",
      name: it.name || it.mol_id,
      target: targetSub,
      statusCls: it.in_stock ? "stock" : "synth",
      statusLabel: it.in_stock
        ? `${fr ? "🟢 Catalogue labo" : "🟢 Vendor catalog"}${it.cas ? " · CAS " + it.cas : ""}`
        : (fr ? "🧪 En validation sourcing" : "🧪 Sourcing check"),
      mdTxt: rmsdTxt,
      boltzChip: `Boltz-2: ${pPct}% (ipTM ${ipStr})`,
      vina_kcal: it.consensus_kcal,
      vinardo_kcal: it.vinardo_kcal,
      le: it.le,
      lle: it.lle,
      sourcing: sourcingTxt,
      assay: assayTxt,
      chem: it.smiles || "",
      actions: acts
    });
  });

  const showWatchCard = (leads.length === 1 && watch.length > 0);
  grid.style.gridTemplateColumns = (leads.length === 1 && !showWatchCard) ? "minmax(0, 760px)" : "";

  const pearlById = {};
  (DATA.targets || []).forEach(trg => {
    (trg.pearls || []).forEach(pr => { pearlById[pr.id] = pr; });
  });
  const enrMap = DATA.finalist_enrichment || {};
  const packMap = {};
  (DATA.lab_packs || []).forEach(lp => { packMap[lp.target_id] = lp; });

  grid.innerHTML = leads.map(p => {
    const pr = pearlById[p.id] || null;
    const tid = (p.id || "").split("_")[0];
    const enr = enrMap[p.id] || null;
    const adm = (enr && enr.admet) ? enr.admet : {};
    const sel = (enr && enr.selectivity) ? enr.selectivity : {};
    const ret = (enr && enr.retrosynthesis) ? enr.retrosynthesis : {};
    const sc = (enr && enr.scoring) ? enr.scoring : {};
    const src = (enr && enr.sourcing) ? enr.sourcing : {};
    const sar = (enr && enr.sar_panel) ? enr.sar_panel : {};

    let statusCls = p.statusCls;
    let statusLabel = p.statusLabel;
    if (src.in_stock && src.cas) {
      statusCls = "stock";
      statusLabel = `${fr ? "🟢 Catalogue labo" : "🟢 Vendor catalog"} · CAS ${src.cas}`;
    }

    const vinaStr = sc.vina_kcal != null ? `${sc.vina_kcal}` : (p.vina_kcal != null ? `${p.vina_kcal}` : (pr && pr.consensus_kcal != null ? `${pr.consensus_kcal}` : "-"));
    const vinardoStr = sc.vinardo_kcal != null ? `${sc.vinardo_kcal}` : (p.vinardo_kcal != null ? `${p.vinardo_kcal}` : "-");
    const leStr = sc.le != null ? `${sc.le}` : (p.le != null ? `${p.le}` : "-");
    const lleStr = sc.lle != null ? `${sc.lle}` : (p.lle != null ? `${p.lle}` : "-");

    let mdVal = p.mdTxt;
    let mdSub = fr ? "Eau explicite 310 K" : "310 K TIP3P water";
    if (pr && Number(pr.md_replicates || 0) >= 3 && Number(pr.md_total_ps || 0) >= 6000) {
      const xm = pr.md_extra_metrics || {};
      const mmg = xm.mmgbsa_kcal_mean != null ? xm.mmgbsa_kcal_mean : pr.md_interaction_kcal;
      const hb = xm.hbond_occupancy_pct != null ? ` · HB ${xm.hbond_occupancy_pct}%` : "";
      mdVal = `3×2 ns · ${pr.md_rmsd_mean_A}±${pr.md_rmsd_std_A || 0} Å`;
      mdSub = (mmg != null ? `MM-GBSA ${mmg}${hb}` : `Explicit 3×2 ns${hb}`);
    }

    const saStr = adm.sa_score != null ? `SA ${adm.sa_score}` : "-";
    const hergStr = adm.herg_risk ? `hERG ${adm.herg_risk}` : "-";
    const dVal = sel.selectivity_delta_kcal != null ? Number(sel.selectivity_delta_kcal) : null;
    const dStr = dVal != null ? `ΔE ${dVal > 0 ? "+" : ""}${dVal.toFixed(2)}` : (adm.solubility_class || "-");
    const admCls = (adm.herg_risk === "ÉLEVÉ" || (dVal != null && dVal > 0)) ? "warn" : "ok";

    // Unified single technical drawer
    const techSections = [`<div class="ed-tech-row"><strong>SMILES / InChIKey :</strong> <code>${escHtml(p.chem)}</code></div>`];
    if (enr) {
      const retTxt = fr ? (ret.route_fr || ret.status || "-") : (ret.route_en || ret.status || "-");
      const vendTxt = (src.top_vendors || []).length ? ` · Vendors: ${(src.top_vendors || []).slice(0, 4).join(", ")}` : "";
      const bbs = (ret.building_blocks || []).map((b, i) => {
        const casTxt = b.cas ? ` · CAS ${escHtml(b.cas)}` : "";
        const lbl = b.pubchem_cid > 0
          ? `<a href="${escHtml(b.vendors_url)}" target="_blank" rel="noopener noreferrer" style="color:var(--accent-dark)">CID ${b.pubchem_cid}${casTxt}${b.has_vendors ? " · Vendors ↗" : " ↗"}</a>`
          : escHtml(fr ? "bloc à façon" : "custom block");
        return `<div><strong>B${i + 1}:</strong> <code>${escHtml(b.smiles || "")}</code> · ${lbl}</div>`;
      }).join("");
      const scoreList = Object.entries(sel.scores || {})
        .sort((a, b) => Number(a[1].affinity_kcal) - Number(b[1].affinity_kcal))
        .slice(0, 6)
        .map(([k, v]) => `${escHtml(v.label || k)}: <strong>${Number(v.affinity_kcal).toFixed(2)}</strong>`)
        .join(" · ");
      const admetTxt = `pH 7.4 charge=${adm.formal_charge ?? 0} (${adm.ionization_note || "-"}) · TPSA=${adm.tpsa} · LogP=${adm.wlogp} · ${adm.solubility_class || ""} · CYP=${adm.cyp_risk || "-"} · PAINS=${(adm.pains || []).length}`;
      techSections.push(`<div class="ed-tech-row"><strong>${fr ? "Synthèse" : "Route"} :</strong> ${escHtml(retTxt)}${escHtml(vendTxt)}${bbs}</div>`);
      techSections.push(`<div class="ed-tech-row"><strong>${fr ? "Contre-docking Vina" : "Counter-docking"} :</strong> ${scoreList || "-"}<br><strong>ADMET :</strong> ${escHtml(admetTxt)}</div>`);

      const sarAnalogs = sar.analogs || [];
      const sarNeg = sar.negative_control || null;
      if (sarAnalogs.length || sarNeg) {
        const aHtml = sarAnalogs.map(a => {
          const stk = a.has_vendors ? `<span style="color:var(--accent-dark);font-weight:600">✓ ${escHtml(a.cas || ("CID " + a.pubchem_cid))}</span>` : escHtml(a.origin || "SAR");
          return `<div>• <code>${escHtml(a.id)}</code> · Vina <strong>${a.vina_kcal}</strong>${a.vinardo_kcal != null ? ` / Vinardo ${a.vinardo_kcal}` : ""} · Sim ${a.tanimoto_to_lead} · ${stk}</div>`;
        }).join("");
        const nHtml = sarNeg
          ? `<div style="margin-top:4px;color:var(--bad)">• <strong>${fr ? "Contrôle négatif" : "Negative control"}</strong> (<code>${escHtml(sarNeg.id)}</code>): Vina <strong>${sarNeg.vina_kcal}</strong> (+${sarNeg.delta_vina_kcal} kcal/mol)</div>`
          : "";
        techSections.push(`<div class="ed-tech-row"><strong>${fr ? `Mini-panel SAR (${sarAnalogs.length} analogues + 1 contrôle)` : `SAR Mini-Panel (${sarAnalogs.length} analogs + 1 negative control)`} :</strong>${aHtml}${nHtml}</div>`);
      }
    }

    const lp = packMap[tid] || null;
    const primaryPackBtn = (lp && lp.zip_rel)
      ? `<a class="btn-primary" style="padding:7px 14px;font-size:13.5px" href="${escHtml(lp.zip_rel)}">📦 ${fr ? `Pack Labo (${lp.size_kb} Ko)` : `Lab Pack (.zip, ${lp.size_kb} KB)`}</a>`
      : "";

    return `
    <div class="lead-card">
      <div class="lead-head">
        <div>
          <div class="lead-title">${escHtml(p.name)}</div>
          <div class="lead-target">${escHtml(p.target)}</div>
        </div>
        <span class="lead-status ${statusCls}">${escHtml(statusLabel)}</span>
      </div>
      <div class="lead-mol-box">
        <img src="mol_2d/${escHtml(p.id)}.svg" alt="${escHtml(p.name)} 2D structure" loading="lazy" onerror="this.parentElement.style.display='none'" />
      </div>
      <div class="lead-plain">
        ${buildLeadNarrative(p, enr, pr)}
      </div>
      <div class="lead-kpi-grid">
        <div class="lead-kpi">
          <div class="lead-kpi-k">${fr ? "Accroche 3D (Vina / Vinardo)" : "3D Binding (Vina / Vinardo)"}</div>
          <div class="lead-kpi-v ok">${escHtml(vinaStr)} / ${escHtml(vinardoStr)}</div>
          <div class="lead-kpi-s">kcal/mol</div>
        </div>
        <div class="lead-kpi">
          <div class="lead-kpi-k">${fr ? "Efficacité (LE · LLE)" : "Efficiency (LE · LLE)"}</div>
          <div class="lead-kpi-v ok">${escHtml(leStr)} · ${escHtml(lleStr)}</div>
          <div class="lead-kpi-s" title="${escHtml(p.boltzChip)}">${escHtml(p.boltzChip)}</div>
        </div>
        <div class="lead-kpi">
          <div class="lead-kpi-k">${fr ? "Stabilité 37 °C (MD eau)" : "37 °C Water MD"}</div>
          <div class="lead-kpi-v ok" title="${escHtml(mdVal)}">${escHtml(mdVal)}</div>
          <div class="lead-kpi-s" title="${escHtml(mdSub)}">${escHtml(mdSub)}</div>
        </div>
        <div class="lead-kpi">
          <div class="lead-kpi-k">${fr ? "Sécurité · Sélectivité" : "Safety · Selectivity"}</div>
          <div class="lead-kpi-v ${admCls}">${escHtml(saStr)} · ${escHtml(dStr)}</div>
          <div class="lead-kpi-s">${escHtml(hergStr)}</div>
        </div>
      </div>
      <div class="lead-summary">
        <div><strong>${fr ? "Essai" : "Assay"} :</strong> ${p.assay}</div>
        <div><strong>${fr ? "Source" : "Source"} :</strong> ${p.sourcing}</div>
      </div>
      <details class="ed-accordion" style="margin-top:0">
        <summary>${fr ? "Détails techniques complets : analogues SAR, ADMET, contre-docking & SMILES" : "Technical details: SAR mini-panel, ADMET, counter-docking & SMILES"}</summary>
        <div class="ed-acc-body">${techSections.join("")}</div>
      </details>
      <div class="lead-actions">
        ${primaryPackBtn}
        ${p.actions.map(a => `<a class="btn-mini" href="${escHtml(a.href)}"${a.ext ? ' target="_blank" rel="noopener noreferrer"' : ''}>${escHtml(a.label)}</a>`).join("")}
      </div>
    </div>`;
  }).join("");

  if (showWatchCard) {
    const watchRowsHtml = watch.slice(0, 5).map(w => {
      const pPct = (Number(w.p_bind || 0) * 100).toFixed(1);
      const ipStr = w.ipTM != null ? Number(w.ipTM).toFixed(2) : "-";
      const phTxt = fmtPhaseB2(w.phase);
      const mdTxt = w.md_verdict
        ? `<span class="pill ok">MD ${w.md_rmsd_mean_A != null ? w.md_rmsd_mean_A + " Å" : "OK"}</span>`
        : `<span class="pill neutral">${fr ? "MD en attente" : "MD pending"}</span>`;
      const missTxt = fr ? (w.missing_step_fr || "") : (w.missing_step_en || "");
      const viewLink = w.id
        ? `<a class="btn-mini" style="padding:4px 10px;font-size:12px" href="targets.html?target=${encodeURIComponent(w.target_id)}&mol=${encodeURIComponent(w.id)}">${fr ? "Fiche" : "View"} →</a>`
        : "";
      return `
        <div style="padding:12px 14px;border:1px solid var(--border);border-radius:10px;background:var(--bg);display:flex;flex-direction:column;gap:8px">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
            <div>
              <strong style="font-size:16px">${escHtml(w.name)}</strong>
              <span class="sub-mini" style="margin-left:6px">${escHtml(w.target_name || String(w.target_id || "").toUpperCase())} · ${escHtml(phTxt)}</span>
            </div>
            <span class="pill ok">Boltz-2 ${pPct}% (ipTM ${ipStr})</span>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;font-size:13px;color:var(--muted)">
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">${mdTxt} <span>${fr ? "Reste :" : "Missing:"} <strong>${escHtml(missTxt)}</strong></span></div>
            ${viewLink}
          </div>
        </div>`;
    }).join("");
    grid.innerHTML += `
      <div class="lead-card" style="justify-content:space-between">
        <div>
          <div class="lead-head">
            <div>
              <div class="lead-title">${fr ? "En validation finale (Boltz-2 ≥ 50 %)" : "In Final Validation (Boltz-2 ≥ 50%)"}</div>
              <div class="lead-target">${fr ? "Candidats en cours de qualification automatique" : "Candidates progressing toward auto-promotion"}</div>
            </div>
            <span class="lead-status synth">⏳ ${fr ? "Suivi temps réel" : "Live queue"}</span>
          </div>
          <p style="font-size:13.5px;color:var(--muted);line-height:1.5;margin:10px 0 14px">
            ${fr
              ? "Toute molécule qui franchit les 4 filtres (Accroche 3D + MD eau 37 °C + Boltz-2 ≥ 70 % + Audit IA sécurité) est automatiquement promue en carte prioritaire ici."
              : "Any molecule clearing all 4 gates (3D docking + 37 °C explicit-water MD + Boltz-2 ≥ 70% + AI safety audit) is automatically promoted to a full Priority card here."}
          </p>
          <div style="display:flex;flex-direction:column;gap:10px">
            ${watchRowsHtml}
          </div>
        </div>
        <div class="lead-actions" style="margin-top:16px">
          <a class="btn-mini" href="#buy-tomorrow">${fr ? "Voir tout le catalogue clinique ↓" : "See full clinical catalog ↓"}</a>
          <a class="btn-mini" href="targets.html">${fr ? "Explorer les cibles →" : "Explore targets →"}</a>
        </div>
      </div>`;
  }

  const negItems = [
    {
      title: fr ? "15-PGDH · Filgotinib écarté par Boltz-2" : "15-PGDH · Filgotinib Excluded by Boltz-2",
      desc: fr
        ? "Stable en MD 5 ns (1,50 Å) mais rejeté par Boltz-2 à 31,1 % — conservé comme contrôle négatif."
        : "Held 1.50 Å in 5 ns MD yet rejected by Boltz-2 at 31.1% — kept as negative repurposing control.",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/boltz2_level3b_results.json"
    },
    {
      title: fr ? "CD38 · BroadHub Launched : 0/8 retenus" : "CD38 · BroadHub Launched: 0/8 passed",
      desc: fr
        ? "1 374 médicaments approuvés dockés sur 4XJT/4XJS ; Boltz-2 valide 78c (87,8 %) mais plafonne les hits Vina à 39,2 %."
        : "1,374 approved drugs docked on 4XJT/4XJS; Boltz-2 confirmed 78c (87.8%) while capping Vina hits at 39.2%.",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/cd38_boltz2_level3b_results.json"
    },
    {
      title: fr ? "NLRP3 · Vague 2 BroadHub : 0/8 retenus" : "NLRP3 · BroadHub Wave 2: 0/8 passed",
      desc: fr
        ? "Les premiers candidats BroadHub V2 ont échoué au contrôle strict MD eau + Boltz-2 (+ADP), évitant des faux positifs."
        : "Initial BroadHub W2 hits failed strict explicit-water MD + Boltz-2 (+ADP) cross-check, preventing false positives.",
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/nlrp3_wave3_boltz2_results.json"
    }
  ];
  b2Safety.forEach(sx => {
    const pPct = (Number(sx.p_bind || 0) * 100).toFixed(1).replace(".", fr ? "," : ".");
    const tLabel = sx.target_name || String(sx.target_id || "").toUpperCase();
    const isPreg = String(sx.name || "").toLowerCase() === "pregnenolone";
    negItems.push({
      title: fr
        ? `${tLabel} · ${sx.name} écartée (${isPreg ? "risque hormonal" : "sécurité"})`
        : `${tLabel} · ${sx.name} excluded (${isPreg ? "endocrine risk" : "safety"})`,
      desc: isPreg
        ? (fr
          ? `Boltz-2 ${pPct} % (vrai liant stéroïdien), mais volontairement écartée : prohormone précurseur du cortisol et de la progestérone/alloprégnanolone (risque TDPM et rétrocontrôle hormonal). Priorité aux bloqueurs non-hormonaux.`
          : `Boltz-2 ${pPct}% (true steroidal fit), intentionally excluded: endogenous prohormone converting to cortisol and progesterone/allopregnanolone (PMDD & HPA feedback risk). Prioritizing non-steroidal blockers.`)
        : (sx.audit_reason || `Boltz-2 ${pPct}% — ${fr ? "écartée par audit sécurité clinique." : "excluded by clinical safety audit."}`),
      href: sx.id ? `targets.html?target=${encodeURIComponent(sx.target_id)}&mol=${encodeURIComponent(sx.id)}` : "https://github.com/MrZaow/open-aging-dock/blob/main/results/boltz2_repurposing_wave1_results.json"
    });
  });
  if (b2Negs.length) {
    const sampleTxt = b2Negs.slice(0, 5).map(x => `${x.name} ${(Number(x.p_bind || 0) * 100).toFixed(1)}%`).join(", ");
    negItems.push({
      title: fr
        ? `Vague 1 Repositionnement · ${b2Negs.length} candidats écartés par Boltz-2`
        : `Repurposing Wave 1 · ${b2Negs.length} candidates excluded by Boltz-2`,
      desc: fr
        ? `Faux positifs Vina/OTC filtrés sous le seuil Boltz-2 : ${sampleTxt}${b2Negs.length > 5 ? "…" : "."}`
        : `Docking/OTC false positives filtered below Boltz-2 cutoff: ${sampleTxt}${b2Negs.length > 5 ? "…" : "."}`,
      href: "https://github.com/MrZaow/open-aging-dock/blob/main/results/boltz2_repurposing_wave1_results.json"
    });
  }
  negGrid.innerHTML = negItems.map(item => `
    <a class="lab-neg-item" href="${escHtml(item.href)}" target="_blank" rel="noopener noreferrer">
      <strong>${escHtml(item.title)} ↗</strong>
      <span>${escHtml(item.desc)}</span>
    </a>`).join("");
}

function renderPurchasableAndPacks() {
  if (!DATA) return;
  const fr = (activeLang === "fr");

  const CLINICAL_PHASES_RES = new Set(["otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4", "phase 3", "phase 2/phase 3", "phase 2", "phase 1/phase 2", "phase 1", "early phase 1"]);
  function formatPhaseRes(phaseVal) {
    const pl = String(phaseVal || "").trim().toLowerCase();
    if (!pl) return "";
    if (fr && pl === "launched") return "Approuvé";
    if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") {
      return fr ? "Libre-service" : "OTC / Nutra";
    }
    return String(phaseVal);
  }
  const pWrap = document.getElementById("purchasableTableWrap");
  const rawItems = (DATA.purchasable_hits && DATA.purchasable_hits.items) ? DATA.purchasable_hits.items : [];
  const pItems = rawItems.filter(it => !it.phase || CLINICAL_PHASES_RES.has(String(it.phase).trim().toLowerCase()));
  if (pWrap) {
    if (!pItems.length) {
      pWrap.innerHTML = `<div style="padding:18px;color:var(--muted)">${fr ? "Catalogue en synchronisation…" : "Catalog syncing…"}</div>`;
    } else {
      pWrap.innerHTML = `
        <table>
          <thead>
            <tr>
              <th>${fr ? "Cible" : "Target"}</th>
              <th>${fr ? "Composé" : "Compound"}</th>
              <th>CAS / ${fr ? "Fournisseurs" : "Vendors"}</th>
              <th>Vina / Vinardo</th>
              <th>LE / LLE</th>
              <th>${fr ? "Validation" : "Validation"}</th>
            </tr>
          </thead>
          <tbody>
            ${pItems.map(it => {
              const stk = it.in_stock
                ? `<span class="pill ok">${fr ? "Catalogue" : "Catalog"}</span>`
                : `<span class="pill neutral">${fr ? "Synthèse" : "Custom"}</span>`;
              const casStr = it.cas ? `<code>${esc(it.cas)}</code>` : (it.pubchem_cid ? `CID ${it.pubchem_cid}` : "—");
              const vendStr = (it.top_vendors && it.top_vendors.length) ? `<div class="sub-mini">${escHtml(it.top_vendors.slice(0,3).join(", "))}</div>` : "";
              const vendLink = it.vendors_url ? `<a href="${escHtml(it.vendors_url)}" target="_blank" rel="noopener noreferrer" style="color:var(--accent-dark);font-weight:600;font-size:13px;white-space:nowrap">PubChem ↗</a>` : "";
              const phTxt = formatPhaseRes(it.phase);
              const srcHtml = [escHtml(it.source || ""), phTxt ? `<span style="color:var(--accent-dark);font-weight:600">${escHtml(phTxt)}</span>` : ""].filter(Boolean).join(" · ");
              const scores = `${it.vina_kcal != null ? it.vina_kcal : "-"} / ${it.vinardo_kcal != null ? it.vinardo_kcal : "-"}`;
              const leStr = `${it.le != null ? it.le : "-"} / ${it.lle != null ? it.lle : "-"}`;
              const valBadge = it.md_verdict
                ? `<span class="pill ok">${escHtml(it.md_verdict)}</span>`
                : (it.audit_verdict ? `<span class="pill neutral">${escHtml(it.audit_verdict)}</span>` : "—");
              return `
                <tr>
                  <td><strong>${escHtml((it.target_id || "").toUpperCase())}</strong></td>
                  <td><strong>${escHtml(it.name || it.mol_id)}</strong><div class="sub-mini">${srcHtml}</div></td>
                  <td><div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">${stk} ${casStr}${vendLink}</div>${vendStr}</td>
                  <td class="num">${escHtml(scores)}</td>
                  <td class="num">${escHtml(leStr)}</td>
                  <td>${valBadge}</td>
                </tr>`;
            }).join("")}
          </tbody>
        </table>`;
    }
  }

  const rep = (DATA.summary && DATA.summary.repurposing_stats) || DATA.repurposing || null;
  const repStrip = document.getElementById("repurposingMiniStrip");
  if (repStrip && rep) {
    const bp = rep.clinical_by_phase || {};
    const mtCount = (rep.multitarget_clinical_drugs || []).length;
    const otcPartFr = (bp["OTC/Nutra"] || 0) > 0 ? `${bp["OTC/Nutra"]} Libre-service · ` : "";
    const otcPartEn = (bp["OTC/Nutra"] || 0) > 0 ? `${bp["OTC/Nutra"]} OTC/Nutra · ` : "";
    repStrip.textContent = fr
      ? `Atlas clinique : ${rep.clinical_unique_drugs || 0} candidats détectés (${otcPartFr}${bp["Launched"] || 0} Approuvés · ${bp["Phase 3"] || 0} Phase 3 · ${bp["Phase 2"] || 0} Phase 2 · ${bp["Phase 1"] || 0} Phase 1)${mtCount ? ` · ${mtCount} multi-cibles` : ""}`
      : `Live clinical atlas: ${rep.clinical_unique_drugs || 0} candidates flagged (${otcPartEn}${bp["Launched"] || 0} Approved · ${bp["Phase 3"] || 0} Phase 3 · ${bp["Phase 2"] || 0} Phase 2 · ${bp["Phase 1"] || 0} Phase 1)${mtCount ? ` · ${mtCount} multi-target` : ""}`;
  }
  const mtDet = document.getElementById("multitargetDetails");
  const mtSum = document.getElementById("multitargetSummary");
  const mtWrap = document.getElementById("multitargetTableWrap");
  const mtList = (rep && rep.multitarget_clinical_drugs) ? rep.multitarget_clinical_drugs : [];
  if (mtDet && mtSum && mtWrap) {
    if (!mtList.length) {
      mtDet.style.display = "none";
    } else {
      mtDet.style.display = "block";
      mtSum.textContent = fr
        ? `Voir les ${mtList.length} médicaments cliniques multi-cibles (2+ cibles)`
        : `View ${mtList.length} multi-target clinical drugs (2+ targets)`;
      mtWrap.innerHTML = `
        <div class="h-scroll">
          <table>
            <thead>
              <tr>
                <th>${fr ? "Médicament" : "Drug"}</th>
                <th>${fr ? "Phase" : "Phase"}</th>
                <th>${fr ? "Cibles" : "Targets"}</th>
                <th>${fr ? "Meilleur score" : "Best score"}</th>
              </tr>
            </thead>
            <tbody>
              ${mtList.map(d => {
                const tgs = d.targets || [];
                const firstTid = tgs[0] || "";
                const href = `targets.html?target=${encodeURIComponent(firstTid)}&mol=${encodeURIComponent(firstTid + "_" + (d.mol_id || ""))}`;
                const tgBadges = tgs.map(tg => `<a class="pill ok" style="text-decoration:none;margin-right:4px" href="targets.html?target=${encodeURIComponent(tg)}&mol=${encodeURIComponent(tg + "_" + (d.mol_id || ""))}">${escHtml(tg.toUpperCase())}</a>`).join("");
                const ph = (fr && String(d.phase || "").toLowerCase() === "launched") ? "Approuvé" : (d.phase || "-");
                return `
                  <tr>
                    <td><a href="${href}" style="color:var(--ink);font-weight:700;text-decoration:none">${escHtml(d.name || d.mol_id)}</a></td>
                    <td><span class="pill neutral">${escHtml(ph)}</span></td>
                    <td>${tgBadges}</td>
                    <td class="num">${d.best_kcal != null ? escHtml(d.best_kcal) + " kcal/mol" : "—"}</td>
                  </tr>`;
              }).join("")}
            </tbody>
          </table>
        </div>`;
    }
  }

  const lpGrid = document.getElementById("labPacksGrid");
  const lpSparseDetails = document.getElementById("labPacksSparseDetails");
  const lpSparseSummary = document.getElementById("labPacksSparseSummary");
  const lpSparseGrid = document.getElementById("labPacksSparseGrid");
  const packs = DATA.lab_packs || [];
  if (lpGrid) {
    const PACK_TARGET_META = {
      "15pgdh": { code: "15-PGDH", fr: "Régénération musculaire", en: "Muscle regeneration" },
      "ephx2": { code: "EPHX2 (sEH)", fr: "Inflammation vasculaire & cerveau", en: "Vascular & brain inflammation" },
      "hsd11b1": { code: "11β-HSD1", fr: "Stress cellulaire & cortisol", en: "Cellular stress & cortisol" },
      "maob": { code: "MAO-B", fr: "Vieillissement cérébral", en: "Brain aging" },
      "nlrp3": { code: "NLRP3", fr: "Inflammation chronique", en: "Chronic inflammation" },
      "rock2": { code: "ROCK2", fr: "Fibrose & rigidité tissulaire", en: "Tissue fibrosis & stiffness" },
      "cd38": { code: "CD38", fr: "Énergie cellulaire (NAD+)", en: "Cellular energy (NAD+)" },
      "nnmt": { code: "NNMT", fr: "Métabolisme & NAD+", en: "Metabolism & NAD+" }
    };
    const stageByTarget = {};
    (DATA.targets || []).forEach(t => {
      const tid = String(t.target_id || t.id || "").toLowerCase();
      if (tid) stageByTarget[tid] = Number(t.milestone_stage || 0);
    });
    const sortedPacks = packs.slice().sort((a, b) => {
      const ta = String(a.target_id || "").toLowerCase();
      const tb = String(b.target_id || "").toLowerCase();
      const sa = stageByTarget[ta] || 0;
      const sb = stageByTarget[tb] || 0;
      const ra = sa >= 5 ? 1 : 0;
      const rb = sb >= 5 ? 1 : 0;
      if (ra !== rb) return rb - ra;
      if (sa !== sb) return sb - sa;
      return Number(b.n_candidates || 0) - Number(a.n_candidates || 0);
    });
    const maturePacks = sortedPacks.filter(lp => Number(lp.n_candidates || 0) >= 3);
    const sparsePacks = maturePacks.length ? sortedPacks.filter(lp => Number(lp.n_candidates || 0) < 3) : [];
    const mainPacks = maturePacks.length ? maturePacks : sortedPacks;

    function getPackMeta(lp) {
      const tid = String(lp.target_id || "").toLowerCase();
      return PACK_TARGET_META[tid] || { code: lp.name || tid.toUpperCase(), fr: "", en: "" };
    }

    function renderPackCard(lp) {
      const tid = String(lp.target_id || "").toLowerCase();
      const stage = stageByTarget[tid] || 0;
      const isReady = stage >= 5;
      const meta = getPackMeta(lp);
      const subTxt = fr ? meta.fr : meta.en;
      const relPct = lp.auroc != null ? Math.round(Number(lp.auroc) * 100) : null;
      const relLabel = relPct != null ? (fr ? `Fiabilité ${relPct} %` : `Reliability ${relPct}%`) : "";
      const badgeHtml = isReady
        ? `<div class="pack-badges"><span class="pill ok">${fr ? "Prêt labo" : "Lab-ready"}</span>${relLabel ? `<span class="pack-rel">${escHtml(relLabel)}</span>` : ""}</div>`
        : (relLabel ? `<div class="pack-badges"><span class="pill neutral">${escHtml(relLabel)}</span></div>` : "");
      const nCand = Number(lp.n_candidates || 0);
      const nStock = Number(lp.n_in_stock || 0);
      const nPoses = Number(lp.n_poses || 0);
      const metaSentence = fr
        ? `Inclut <strong>${nCand} ${nCand > 1 ? "candidats" : "candidat"}</strong>${nStock > 0 ? ` (dont ${nStock} ${nStock > 1 ? "achetables" : "achetable"})` : ""}${nPoses > 0 ? `, ${nPoses} ${nPoses > 1 ? "structures 3D" : "structure 3D"} pour PyMOL` : ""} et le protocole de test.`
        : `Includes <strong>${nCand} ${nCand === 1 ? "candidate" : "candidates"}</strong>${nStock > 0 ? ` (${nStock} purchasable)` : ""}${nPoses > 0 ? `, ${nPoses} ${nPoses === 1 ? "3D structure" : "3D structures"} for PyMOL` : ""}, and the assay protocol.`;
      return `
      <div class="pack-card${isReady ? " lab-ready" : ""}">
        <div>
          <div class="pack-head">
            <div>
              <strong>${escHtml(meta.code)}</strong>
              ${subTxt ? `<div class="pack-sub">${escHtml(subTxt)}</div>` : ""}
            </div>
            ${badgeHtml}
          </div>
          <div class="pack-meta" style="margin-top:10px">
            ${metaSentence}
          </div>
          <div class="pack-proto" style="margin-top:10px">
            <strong>${fr ? "Témoin de référence" : "Reference control"} :</strong> ${escHtml(lp.positive_control)}
          </div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          <a class="btn-primary" style="padding:8px 14px;font-size:13.5px" href="${escHtml(lp.zip_rel)}">📦 ${fr ? "Télécharger .zip" : "Download .zip"} (${lp.size_kb} ${fr ? "Ko" : "KB"})</a>
          <a class="btn-mini" href="targets.html?target=${escHtml(lp.target_id)}">${fr ? "Voir la cible" : "View target"} →</a>
        </div>
      </div>`;
    }

    lpGrid.innerHTML = !mainPacks.length
      ? `<div style="padding:18px;color:var(--muted)">${fr ? "Dossiers .zip en cours de génération." : "Lab packs (.zip) currently updating."}</div>`
      : mainPacks.map(renderPackCard).join("");

    if (lpSparseDetails && lpSparseSummary && lpSparseGrid) {
      if (sparsePacks.length > 0) {
        const codes = sparsePacks.map(lp => getPackMeta(lp).code).join(", ");
        lpSparseSummary.textContent = fr
          ? `Autres cibles en début de criblage (${sparsePacks.length}) — ${codes}`
          : `Early-stage targets (${sparsePacks.length}) — ${codes}`;
        lpSparseGrid.innerHTML = sparsePacks.map(renderPackCard).join("");
        lpSparseDetails.style.display = "";
      } else {
        lpSparseDetails.style.display = "none";
      }
    }
  }

  const lWrap = document.getElementById("ledgerTableWrap");
  const entries = (DATA.wetlab_ledger && DATA.wetlab_ledger.entries) ? DATA.wetlab_ledger.entries : [];
  const STATUS_I18N = {
    AWAITING_BENCH_ASSAY: fr ? "En attente de test labo" : "Awaiting bench test",
    ACTIVE: fr ? "Actif confirmé" : "Active",
    INACTIVE: fr ? "Inactif" : "Inactive",
    IN_PROGRESS: fr ? "Test en cours" : "In progress"
  };
  if (lWrap) {
    lWrap.innerHTML = !entries.length
      ? `<div style="padding:18px;color:var(--muted)">${fr ? "Aucune entrée pour l'instant." : "No ledger entries yet."}</div>`
      : `<table>
          <thead>
            <tr>
              <th>${fr ? "Cible" : "Target"}</th>
              <th>${fr ? "Composé" : "Compound"}</th>
              <th>${fr ? "Statut paillasse" : "Bench Status"}</th>
              <th>${fr ? "Essai & Disponibilité" : "Assay & Sourcing"}</th>
            </tr>
          </thead>
          <tbody>
            ${entries.map(e => {
              const cls = e.status === "ACTIVE" ? "ok" : (e.status === "INACTIVE" ? "warn" : "neutral");
              const stTxt = STATUS_I18N[e.status] || String(e.status || "");
              const tLabel = fr ? (e.target_name_fr || e.target_name || e.target_id) : (e.target_name || e.target_id);
              const icTxt = fr ? (e.measured_ic50_fr || e.measured_ic50 || "") : (e.measured_ic50 || "");
              const asTxt = fr ? (e.assay_fr || e.assay || "") : (e.assay || "");
              const srTxt = fr ? (e.sourcing_fr || e.sourcing || "") : (e.sourcing || "");
              return `<tr>
                <td><strong>${escHtml(tLabel)}</strong></td>
                <td><strong>${escHtml(e.compound_name || e.compound_id)}</strong><div class="sub-mini"><code>${escHtml(e.compound_id)}</code></div></td>
                <td><span class="pill ${cls}">${escHtml(stTxt)}</span><div class="sub-mini">${escHtml(icTxt)}</div></td>
                <td><div>${escHtml(asTxt)}</div><div class="sub-mini">${escHtml(srTxt)}</div></td>
              </tr>`;
            }).join("")}
          </tbody>
        </table>`;
  }
}

function esc(v) { return escHtml(v); }

function onLangChanged() {
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderLabReady();
  renderPurchasableAndPacks();
}

function init() {
  applyStaticI18n();
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderLabReady();
  renderPurchasableAndPacks();
  refreshTargetTotals();
}

window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def _build_targets_html() -> str:
    head = _render_head(
        "Aging Targets — OpenAgingLab",
        "Our 8 validated biological aging proteins: mechanism, current top candidate, excluded leads, integrated 3D pocket view, and 11-target matrix.",
        "https://openaginglab.org/targets.html",
        og_type="website",
        need_3dmol=True,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("targets") + r"""
  <main class="wrap-wide">
    <section class="page-head" style="padding:4px 0 16px;margin-bottom:16px">
      <div>
        <h1 style="margin:0 0 6px;font-size:clamp(28px,3.2vw,38px)" data-i18n-html="obsPageTitle">Aging <em>targets.</em></h1>
        <p class="page-lead" style="font-size:15px" data-i18n-html="obsPageLead">Our 8 validated biological proteins: aging role, current top candidate, excluded leads, and integrated molecular inspection.</p>
      </div>
      <div class="sub-mini" id="updatedAt"></div>
    </section>

    <div class="tabs" id="targetTabs"></div>
    <div class="grid">
      <div class="panel">
        <h2 id="targetTitle" style="font-family:var(--serif);font-size:23px;font-weight:500;margin:0 0 8px"></h2>
        <div class="rationale" id="targetRationale"></div>
        <div class="badges" id="targetBadges"></div>
        <div class="tstatus-grid" id="targetStatusStrip"></div>
        <div class="filter-bar">
          <div class="filter-chips" id="filterChips">
            <button type="button" class="f-chip active" data-filter="all" onclick="setFilter('all')"><span data-i18n="fAll">All</span> <span class="f-count" id="fc-all"></span></button>
            <button type="button" class="f-chip" data-filter="accessible" onclick="setFilter('accessible')"><span data-i18n="fAccessible">OTC &amp; Approved</span> <span class="f-count" id="fc-accessible"></span></button>
            <button type="button" class="f-chip" data-filter="validated" onclick="setFilter('validated')"><span data-i18n="fValidated">Validated</span> <span class="f-count" id="fc-validated"></span></button>
          </div>
          <input type="search" class="search-input" id="molSearch" data-i18n-placeholder="searchPlaceholder" placeholder="Search molecule or source…" oninput="onSearchInput()" />
        </div>
        <div class="table-wrap" id="hitsTableWrap">
          <table>
            <thead>
              <tr>
                <th class="col-mol" data-i18n="colMol">Molecule</th>
                <th class="col-score" title="Consensus Vina affinity (kcal/mol)" data-i18n="colScore">Score</th>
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
        <h2 style="font-family:var(--serif);font-size:21px;font-weight:500;margin:0 0 12px" data-i18n="viewerTitle">3D Catalytic Pocket Viewer</h2>
        <div id="viewer3d"></div>
        <div class="pose-meta" id="poseMeta" data-i18n="posePlaceholder">Click any molecule with a 3D pose to inspect it in the binding pocket.</div>
      </div>
    </div>

    <section class="sec-block" id="matrix" style="margin-top:34px;margin-bottom:16px">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="benchTitle">Full 11-Target Validation Matrix</h2>
        <a class="sec-link" href="method.html" data-i18n="benchMethodLink">Method &amp; ≥ 0.70 gate →</a>
      </div>
      <p class="sub" style="margin:0 0 14px" data-i18n="benchExplain">Before screening thousands of molecules, each target must score AUROC ≥ 0.70 — proving our simulator reliably separates known drugs from decoys.</p>
      <div class="tbl-card h-scroll" id="benchmarksWrap"></div>
    </section>

""" + _render_footer() + r"""
  </main>

""" + _render_dossier_modal() + r"""

<script>
""" + _COMMON_JS + r"""
let activeTargetIdx = 0;
let activeFilter = "all";
let currentPage = 1;
const pageSize = 12;
let selectedPoseId = "";
let viewer = null;

const LAB_READY_OBS = {
  "15pgdh_BROAD_02565": {
    enStatus: "Vendor catalog · CAS 585543-15-3",
    frStatus: "Catalogue labo · CAS 585543-15-3",
    enAssay: "15-PGDH recombinant assay vs SW033291 (IC50 1.5 nM); check p38 MAPK selectivity.",
    frAssay: "Essai 15-PGDH recombinante vs SW033291 (IC50 1,5 nM) ; vérifier sélectivité p38 MAPK.",
    pubchem: "https://pubchem.ncbi.nlm.nih.gov/compound/11552706#section=Chemical-Vendors"
  }
};

const I18N = mergeI18n({
  en: {
    obsPageTitle: "Aging <em>targets.</em>",
    obsPageLead: "Our 8 validated biological proteins: aging role, current top candidate, excluded leads, and integrated molecular inspection.",
    benchTitle: "Full 11-Target Validation Matrix",
    benchMethodLink: "Method & ≥ 0.70 gate →",
    benchExplain: "Before screening thousands of molecules, each target must score AUROC ≥ 0.70 — proving our simulator reliably separates known drugs from decoys.",
    fAll: "All",
    fAccessible: "OTC & Approved",
    fValidated: "Validated",
    searchPlaceholder: "Search molecule or source…",
    colMol: "Molecule",
    colScore: "Score",
    colStatus: "Status",
    viewerTitle: "3D Catalytic Pocket Viewer",
    posePlaceholder: "Click any molecule with a 3D pose to inspect it in the binding pocket.",
    blockedTabsLink: "paused →",
    emptyFilter: "No molecule matches this filter.",
    emptyTargetClinical: "Screening OTC supplements and clinical drugs on this target in progress…",
    showingFmt: (a, b, tot) => `${a}–${b} of ${tot} candidate${tot > 1 ? 's' : ''}`,
    prevBtn: "← Prev",
    nextBtn: "Next →",
    benchOk: "Simulator Validated",
    benchWarn: "PAUSED (< 0.70 AUROC)",
    inProg: "pending",
    cutoffBadge: "Cutoff:",
    noPoseTarget: "No 3D pose available for this target yet."
  },
  fr: {
    obsPageTitle: "Les cibles du <em>vieillissement.</em>",
    obsPageLead: "Nos 8 protéines actives : rôle contre le vieillissement, meilleur candidat actuel, pistes déjà écartées et inspection moléculaire intégrée.",
    benchTitle: "Matrice complète des 11 cibles",
    benchMethodLink: "Méthode & seuil ≥ 0,70 →",
    benchExplain: "Avant de lancer un criblage, chaque cible doit atteindre un score AUROC ≥ 0,70 : le simulateur doit prouver qu'il sait reconnaître les vrais médicaments connus.",
    fAll: "Tous",
    fAccessible: "Libre-service & Approuvés",
    fValidated: "Validés",
    searchPlaceholder: "Rechercher molécule ou source…",
    colMol: "Molécule",
    colScore: "Score",
    colStatus: "Statut",
    viewerTitle: "Visualiseur 3D de la poche catalytique",
    posePlaceholder: "Cliquez sur une molécule avec pose 3D pour l'inspecter dans la poche.",
    blockedTabsLink: "en pause →",
    emptyFilter: "Aucune molécule ne correspond à ce filtre.",
    emptyTargetClinical: "Criblage des compléments libre-service et médicaments cliniques en cours sur cette cible…",
    showingFmt: (a, b, tot) => `${a}–${b} sur ${tot} candidat${tot > 1 ? 's' : ''}`,
    prevBtn: "← Préc.",
    nextBtn: "Suiv. →",
    benchOk: "Simulateur validé",
    benchWarn: "EN PAUSE (< 0,70 AUROC)",
    inProg: "en cours",
    cutoffBadge: "Seuil :",
    noPoseTarget: "Aucune pose 3D disponible pour cette cible pour le moment."
  }
});

function renderTabs() {
  const el = document.getElementById("targetTabs");
  if (!el || !DATA) return;
  let blockedCount = 0;
  const buttons = DATA.targets.map((trg, i) => {
    if (!trg.benchmark_passed && i !== activeTargetIdx) {
      blockedCount += 1;
      return "";
    }
    if (!trg.benchmark_passed) blockedCount += 1;
    return `<button class="tab ${i===activeTargetIdx?'active':''}" onclick="selectTarget(${i})">${escHtml(trg.gene)} · ${(trg.docked_count || 0).toLocaleString()}</button>`;
  }).join("");
  const blockedLink = blockedCount > 0
    ? `<a class="tab" href="#matrix" style="opacity:.7;text-decoration:none">${blockedCount} ${escHtml(t("blockedTabsLink"))}</a>`
    : "";
  el.innerHTML = buttons + blockedLink;
}

function getTierRank(row) {
  if (LAB_READY_OBS[row.id]) return -1;
  if (row.audit_verdict === "PROMISING_NOVEL") return 0;
  if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") return 6;
  if (String(row.md_verdict || "").startsWith("STABLE")) return 1;
  if (isRowAccessible(row)) return 2;
  if (String(row.phase || "").toLowerCase().includes("phase 3")) return 3;
  const st = String(row.status || "");
  if (st.startsWith("FAIL_")) return 5;
  return 4;
}

function getSortedRows(trg) {
  const merged = [...trg.pearls, ...trg.top_hits.filter(h => !trg.pearls.some(p => p.id === h.id))]
    .filter(isRowClinical);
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

const CLINICAL_PHASES = new Set(["otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4", "phase 3", "phase 2/phase 3", "phase 2", "phase 1/phase 2", "phase 1", "early phase 1"]);
const ACCESSIBLE_PHASES = new Set(["otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"]);

function formatPhaseLabel(phaseVal, fr) {
  const pl = String(phaseVal || "").trim().toLowerCase();
  if (fr && pl === "launched") return "Approuvé";
  if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") {
    return fr ? "Libre-service" : "OTC / Nutra";
  }
  return phaseVal;
}

function isRowClinical(row) {
  return CLINICAL_PHASES.has(String(row.phase || "").trim().toLowerCase());
}

function isRowAccessible(row) {
  return ACCESSIBLE_PHASES.has(String(row.phase || "").trim().toLowerCase());
}

function isRowValidated(row) {
  return !!LAB_READY_OBS[row.id]
    || String(row.md_verdict || "").startsWith("STABLE")
    || row.audit_verdict === "PROMISING_NOVEL";
}

function rowMatchesFilter(row) {
  if (activeFilter === "accessible" && !isRowAccessible(row)) return false;
  if (activeFilter === "validated" && !isRowValidated(row)) return false;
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
    accessible: allRows.filter(isRowAccessible).length,
    validated: allRows.filter(isRowValidated).length
  };
  for (const [k, v] of Object.entries(counts)) {
    const el = document.getElementById("fc-" + k);
    if (el) el.textContent = `(${v})`;
  }
}

function formatMdDuration(reps, psVal) {
  const ps = Number(psVal || 0);
  if (ps >= 1000) {
    const ns = ps / 1000;
    const nsTxt = Number.isInteger(ns) ? String(ns) : ns.toFixed(1);
    return reps > 1 ? `${reps}×${nsTxt}ns` : `${nsTxt}ns`;
  }
  const base = Math.round(ps || 100);
  return reps > 1 ? `${reps}×${base}ps` : `${base}ps`;
}

function getStatusPill(row) {
  const fr = (activeLang === "fr");
  let pill = "";
  if (LAB_READY_OBS[row.id]) {
    pill = `<span class="pill audit-ok">🧪 ${fr ? 'PAILLASSE' : 'LAB-READY'}</span>`;
  } else if (row.audit_verdict === "PROMISING_NOVEL") {
    pill = `<span class="pill audit-ok">${fr ? 'AUDITÉ IA · PROMETTEUR' : 'AI · PROMISING'}</span>`;
  } else if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") {
    pill = `<span class="pill audit-rej">${fr ? 'AUDITÉ IA · ÉCARTÉ' : 'AI · REJECTED'}</span>`;
  } else if (row.audit_verdict) {
    pill = `<span class="pill audit-other">${fr ? 'AUDITÉ IA' : 'AI AUDITED'}</span>`;
  } else {
    const st = String(row.status || "");
    if (st === "CANDIDAT_3D" || st === "PASS_PEARL" || st === "PEARL") {
      pill = `<span class="pill cand3d">${fr ? 'CANDIDAT 3D' : '3D HIT'}</span>`;
    } else if (st === "PASS_STRONG_HIT") {
      pill = `<span class="pill hit">${fr ? 'HIT FORT' : 'STRONG HIT'}</span>`;
    } else if (st.startsWith("FAIL_")) {
      pill = `<span class="pill fail">STAGE 2 FAIL</span>`;
    } else {
      pill = `<span class="pill s1">STAGE 1</span>`;
    }
  }
  if (row.md_verdict) {
    const mv = String(row.md_verdict);
    const reps = Number(row.md_replicates || 1);
    const stdTxt = (reps > 1 && row.md_rmsd_std_A != null) ? `±${row.md_rmsd_std_A}` : "";
    const rmsdTxt = row.md_rmsd_mean_A != null ? ` · ${row.md_rmsd_mean_A}${stdTxt} Å` : "";
    const durTxt = (reps > 1 || Number(row.md_ps || 0) >= 1000) ? ` ${formatMdDuration(reps, row.md_ps)}` : "";
    if (mv.startsWith("STABLE")) {
      pill += `<span class="pill md-ok">MD${durTxt} STABLE${rmsdTxt}</span>`;
    } else if (mv.startsWith("MARGINAL")) {
      pill += `<span class="pill md-warn">MD${durTxt} MARGINAL${rmsdTxt}</span>`;
    } else {
      pill += `<span class="pill md-bad">MD${durTxt} ${fr ? 'INSTABLE' : 'UNSTABLE'}${rmsdTxt}</span>`;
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
    const msg = allRows.length === 0 ? t("emptyTargetClinical") : t("emptyFilter");
    tbody.innerHTML = `<tr><td colspan="3" style="color:var(--muted)">${escHtml(msg)}</td></tr>`;
    if (summaryEl) summaryEl.textContent = "0";
    if (pagerEl) pagerEl.innerHTML = "";
    return;
  }
  const totalPages = Math.max(1, Math.ceil(rows.length / pageSize));
  if (currentPage > totalPages) currentPage = totalPages;
  const startIdx = (currentPage - 1) * pageSize;
  const pageRows = rows.slice(startIdx, startIdx + pageSize);
  const fr = (activeLang === "fr");
  tbody.innerHTML = pageRows.map(row => {
    const sc = row.consensus_kcal ?? row.score_kcal;
    const has3d = !!DATA.poses[row.id];
    const sel = row.id === selectedPoseId ? "selected" : "";
    const subParts = [escHtml(row.source || "")];
    if (row.phase && row.phase !== "-") {
      if (isRowClinical(row)) {
        const phTxt = formatPhaseLabel(row.phase, fr);
        subParts.push(`<span style="color:var(--accent-dark);font-weight:600">${escHtml(phTxt)}</span>`);
      } else {
        subParts.push(escHtml(row.phase));
      }
    }
    const subHtml = subParts.filter(Boolean).join(" · ");
    const subTitle = [row.source || "", (row.phase && row.phase !== "-") ? row.phase : ""].filter(Boolean).join(" · ");
    return `<tr class="${has3d ? 'clickable' : ''} ${sel}" data-row-id="${escHtml(row.id)}" onclick="showPose('${escHtml(trg.target_id)}','${escHtml(row.id)}',true)">
      <td><span class="mol-name">${escHtml(row.name)}</span><span class="mol-sub" title="${escHtml(subTitle)}">${subHtml}</span></td>
      <td class="num-col"><strong>${sc}</strong></td>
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
    `;
  }
}

const TARGET_FR_META = {
  "15pgdh": {
    name: "15-Hydroxyprostaglandine déshydrogénase [NAD+] (15-PGDH)",
    rationale: "La 15-PGDH dégrade la prostaglandine E2 (PGE2) ; son inhibition restaure la PGE2 tissulaire, régénère la masse et la force musculaires liées à l'âge et accélère la réparation des tissus (Palla et al., Science 2021).",
    benefitFr: "la régénération musculaire et tissulaire",
    benefitEn: "aged muscle and tissue regeneration"
  },
  "cd38": {
    name: "Hydrolase CD38 — dégradation du NAD+ (CD38)",
    rationale: "CD38 est la principale ectoenzyme consommatrice de NAD+, fortement surexprimée avec l'âge ; son inhibition préserve le NAD+ cellulaire et soutient l'énergie métabolique (Camacho-Pereira et al., Cell Metabolism 2016).",
    benefitFr: "la préservation du NAD+ et de l'énergie cellulaire",
    benefitEn: "preserving cellular NAD+ and metabolic energy"
  },
  "cgas": {
    name: "Synthase cGAS — inflammation sénescente (cGAS)",
    rationale: "cGAS détecte l'ADN cytosolique des cellules sénescentes et alimente l'inflammation chronique via la voie cGAS-STING ; son inhibition freine la neuro-inflammation et le déclin fonctionnel lié à l'âge (Gulen et al., Nature 2023).",
    benefitFr: "la réduction de l'inflammation liée aux cellules sénescentes",
    benefitEn: "suppressing senescent-cell inflammation"
  },
  "ephx2": {
    name: "Époxyde hydrolase soluble (sEH / EPHX2)",
    rationale: "La sEH dégrade les lipides protecteurs anti-inflammatoires (EETs) ; son blocage protège les vaisseaux, préserve les mitochondries et freine le déclin cérébrovasculaire et cognitif lié à l'âge (Ghosh et al., PNAS 2020).",
    benefitFr: "la protection vasculaire, mitochondriale et cérébrale",
    benefitEn: "vascular, mitochondrial, and brain protection"
  },
  "hsd11b1": {
    name: "11β-hydroxystéroïde déshydrogénase 1 (11β-HSD1)",
    rationale: "11β-HSD1 réactive le cortisol localement dans le cerveau, les muscles, la peau et le tissu adipeux âgés, favorisant sarcopénie et fragilité tissulaire ; son inhibition sélective améliore régénération et cognition (Sooy et al., J. Neurosci. 2010).",
    benefitFr: "la limitation de l'excès local de cortisol dans les tissus âgés",
    benefitEn: "curbing excess local cortisol in aged tissues"
  },
  "maob": {
    name: "Monoamine oxydase B (MAO-B)",
    rationale: "L'expression de MAO-B augmente de 3 à 4× dans le cerveau vieillissant, générant un stress oxydatif (H2O2) et une neuro-inflammation chroniques ; son inhibition réversible protège les neurones dopaminergiques et la cognition.",
    benefitFr: "la protection contre le stress oxydatif et le vieillissement cérébral",
    benefitEn: "protecting against oxidative stress and brain aging"
  },
  "nlrp3": {
    name: "Inflammasome NLRP3 (NLRP3)",
    rationale: "L'activation de l'inflammasome NLRP3 entretient l'inflammation chronique liée à l'âge (IL-1β / IL-18) ; son inhibition génétique ou pharmacologique prolonge la durée de vie en bonne santé chez la souris (Youm et al., Cell Metabolism 2013).",
    benefitFr: "le freinage de l'inflammation chronique liée à l'âge",
    benefitEn: "curbing chronic age-linked inflammation"
  },
  "nnmt": {
    name: "Nicotinamide N-méthyltransférase (NNMT)",
    rationale: "NNMT méthyle le nicotinamide et épuise les réserves de NAD+ dans le muscle squelettique et le tissu adipeux âgés ; son inhibition sélective relance les cellules souches musculaires et la santé métabolique (Neelakantan et al., Biochem. Pharmacol. 2019).",
    benefitFr: "la préservation des précurseurs du NAD+ et la régénération musculaire",
    benefitEn: "preserving NAD+ precursors and muscle regeneration"
  },
  "rock2": {
    name: "Protéine kinase ROCK2 (ROCK2)",
    rationale: "La signalisation ROCK2 favorise le raidissement vasculaire, la fibrose des organes et le remodelage inflammatoire liés à l'âge ; son inhibition sélective réduit la fibrose tissulaire et le vieillissement vasculaire.",
    benefitFr: "la réduction de la fibrose des tissus et de la rigidité vasculaire",
    benefitEn: "reducing tissue fibrosis and vascular stiffening"
  },
  "sirt2": {
    name: "Désacétylase sirtuine-2 (SIRT2)",
    rationale: "SIRT2 régule la protéostase, le cytosquelette et la neuro-inflammation dans le cerveau vieillissant ; son inhibition sélective protège contre la toxicité neuronale liée à l'âge (Outeiro et al., Science 2007).",
    benefitFr: "la protéostase et la protection neuronale",
    benefitEn: "proteostasis and neuronal protection"
  },
  "usp7": {
    name: "Hydrolase USP7 — sénolyse p53 (USP7)",
    rationale: "USP7 stabilise MDM2 et empêche l'élimination naturelle par p53 des cellules sénescentes ; ses inhibiteurs agissent comme sénolytiques sélectifs pour éliminer les cellules sénescentes des tissus âgés (He et al., Aging Cell 2020).",
    benefitFr: "l'élimination ciblée des cellules sénescentes",
    benefitEn: "selective clearance of senescent cells"
  }
};

function updateTargetHeader(trg) {
  const fr = (activeLang === "fr");
  const metaFr = TARGET_FR_META[trg.target_id];
  const dispName = (fr && metaFr) ? metaFr.name : trg.name;
  const dispRat = (fr && metaFr) ? metaFr.rationale : trg.aging_rationale;
  document.getElementById("targetTitle").textContent = `${dispName} [${trg.uniprot}]`;
  document.getElementById("targetRationale").textContent = dispRat;
  const benchBadge = trg.benchmark_passed
    ? `<span class="badge ok">${escHtml(t("benchOk"))} · AUROC ${trg.auroc ?? '-'} · EF10% ${trg.ef10 ?? '-'}x</span>`
    : `<span class="badge warn">${escHtml(t("benchWarn"))} · AUROC ${trg.auroc ?? t("inProg")}</span>`;
  const lp = (DATA.lab_packs || []).find(x => x.target_id === trg.target_id);
  const lpBadge = lp
    ? `<a class="badge ok" style="text-decoration:none" href="${escHtml(lp.zip_rel)}">📦 ${fr ? "Pack Labo (.zip)" : "Lab Pack (.zip)"} (${lp.size_kb} KB)</a>`
    : "";
  document.getElementById("targetBadges").innerHTML = `
    ${benchBadge}
    <span class="badge">${escHtml(t("cutoffBadge"))} ${trg.pearl_cutoff} kcal/mol</span>
    ${lpBadge}`;

  const stripEl = document.getElementById("targetStatusStrip");
  if (stripEl) {
    const tid = trg.target_id;
    const top = trg.top_clinical;
    const b2 = DATA.boltz2_summary || {};
    const fmtPct = (p) => `${(Number(p) * 100).toFixed(1).replace(".", fr ? "," : ".")}${fr ? " %" : "%"}`;

    let topHtml = "";
    if (top && top.name) {
      const phTxt = top.phase ? ` · ${formatPhaseLabel(top.phase, fr)}` : "";
      const b2Txt = top.boltz2_prob != null ? ` · Boltz-2 ${fmtPct(top.boltz2_prob)}` : "";
      const mdOk = String(top.md_verdict || "").startsWith("STABLE");
      const mdTxt = (!top.boltz2_prob && mdOk) ? (fr ? " · Stable 37 °C" : " · Stable 37 °C") : "";
      const canFocus = Boolean(top.id && DATA.poses && DATA.poses[top.id]);
      const nameNode = canFocus
        ? `<a href="#viewerPanel" onclick="showPose('${escHtml(tid)}','${escHtml(top.id)}',true);return false;" style="color:var(--accent-dark);font-weight:700;text-decoration:none">${escHtml(top.name)}</a>`
        : `<strong>${escHtml(top.name)}</strong>`;
      topHtml = `<div class="tstatus-box ok">
        <div class="tstatus-k">${fr ? "Top candidat actuel" : "Current top candidate"}</div>
        <div>${nameNode}${escHtml(phTxt + b2Txt + mdTxt)}</div>
      </div>`;
    } else {
      topHtml = `<div class="tstatus-box">
        <div class="tstatus-k">${fr ? "Top candidat actuel" : "Current top candidate"}</div>
        <div>${fr ? "Tri 3D des compléments & médicaments en cours" : "3D sweep of OTC & clinical drugs in progress"}</div>
      </div>`;
    }

    const negNames = [];
    const seenNeg = new Set();
    const pushNeg = (label) => {
      const clean = String(label || "").trim();
      const key = clean.toLowerCase();
      if (!clean || seenNeg.has(key)) return;
      seenNeg.add(key);
      negNames.push(clean);
    };
    (b2.safety_excluded || []).forEach(x => {
      if (x.target_id === tid) pushNeg(`${x.name} (${fmtPct(x.p_bind)}, ${fr ? "écartée" : "excluded"})`);
    });
    (b2.negatives || []).forEach(x => {
      if (x.target_id === tid) pushNeg(`${x.name} (${fmtPct(x.p_bind)})`);
    });
    if (tid === "15pgdh") pushNeg("filgotinib (31,1 %)");
    const clinRej = (trg.pearls || []).filter(p => isRowClinical(p) && p.audit_verdict === "REJECTED_CLINICAL_SAFETY");
    clinRej.forEach(p => pushNeg(p.name));

    const extraNotes = [];
    if (tid === "cd38") extraNotes.push(fr ? "vague BroadHub 0/8" : "BroadHub wave 0/8");
    if (tid === "nlrp3") extraNotes.push(fr ? "vague 2 0/8" : "Wave 2 0/8");

    let minedTxt = fr ? "Aucune piste écartée pour l'instant" : "No excluded clinical leads yet";
    if (negNames.length > 0) {
      const shown = negNames.slice(0, 3).map(escHtml).join(", ");
      const rest = negNames.length - 3;
      const moreTxt = rest > 0 ? (fr ? ` (+${rest} autres écartées)` : ` (+${rest} more excluded)`) : "";
      const noteTxt = extraNotes.length ? ` · ${extraNotes.map(escHtml).join(", ")}` : "";
      minedTxt = `${shown}${escHtml(moreTxt)}${noteTxt}`;
    } else if (extraNotes.length) {
      minedTxt = extraNotes.map(escHtml).join(", ");
    }

    stripEl.innerHTML = topHtml + `<div class="tstatus-box">
      <div class="tstatus-k">${fr ? "Pistes déjà écartées / minées" : "Excluded & mined leads"}</div>
      <div>${minedTxt}</div>
    </div>`;
  }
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

function findBoltz2Match(tid, rowName) {
  const b2 = (DATA && DATA.boltz2_summary) ? DATA.boltz2_summary : {};
  const lname = String(rowName || "").trim().toLowerCase();
  if (!lname) return null;
  const lists = [
    ["promoted", b2.promoted_finalists || []],
    ["watchlist", b2.watchlist || []],
    ["safety", b2.safety_excluded || []],
    ["negative", b2.negatives || []]
  ];
  for (const [kind, arr] of lists) {
    for (const item of arr) {
      if (item.target_id === tid && String(item.name || "").trim().toLowerCase() === lname) {
        return { kind, item };
      }
    }
  }
  return null;
}

function buildPoseSummaryHtml(trg, row, poseId, fr) {
  const tid = trg.target_id;
  const gene = tid === "15pgdh" ? "15-PGDH" : (trg.gene || tid.toUpperCase());
  const metaT = TARGET_FR_META[tid];
  const benefit = metaT ? (fr ? metaT.benefitFr : metaT.benefitEn) : (trg.pillar || gene);
  const pl = String(row.phase || "").trim().toLowerCase();

  let whatTxt = fr ? "un composé candidat" : "a candidate compound";
  if (pl === "otc/nutra" || pl === "otc" || pl === "nutraceutical" || pl === "gras") {
    whatTxt = fr ? "un composé déjà disponible en libre-service (complément / nutraceutique)" : "an accessible OTC supplement or nutraceutical";
  } else if (pl === "launched" || pl === "approved" || pl === "phase 4") {
    whatTxt = fr ? "un médicament humain déjà commercialisé" : "an already approved human medicine";
  } else if (pl === "phase 3" || pl === "phase 2/phase 3") {
    whatTxt = fr ? "un médicament avancé évalué jusqu'en Phase 3 chez l'humain" : "a late-stage human drug candidate (up to Phase 3)";
  } else if (pl.includes("phase")) {
    whatTxt = fr ? `un médicament clinique humain (${row.phase})` : `a human clinical-stage drug (${row.phase})`;
  }

  const scNum = Number(row.consensus_kcal ?? row.score_kcal ?? 0);
  const scFmt = fr ? scNum.toFixed(2).replace(".", ",") : scNum.toFixed(2);
  const qualTxt = scNum <= -10.5
    ? (fr ? "une très forte accroche 3D" : "a very strong 3D pocket fit")
    : (scNum <= -9.5 ? (fr ? "une forte accroche 3D" : "a strong 3D pocket fit") : (fr ? "une bonne accroche 3D" : "a favorable 3D pocket fit"));
  const contactsTxt = row.contacts ? (fr ? `, ${row.contacts} contacts` : `, ${row.contacts} contacts`) : "";

  const sentence1 = fr
    ? `<strong>${escHtml(row.name)}</strong> est ${whatTxt}. Nos calculs indiquent ${qualTxt} (<code>${scFmt} kcal/mol</code>${contactsTxt}) dans la poche de <strong>${escHtml(gene)}</strong>, une cible liée à ${benefit}.`
    : `<strong>${escHtml(row.name)}</strong> is ${whatTxt}. Our calculations show ${qualTxt} (<code>${scFmt} kcal/mol</code>${contactsTxt}) in the pocket of <strong>${escHtml(gene)}</strong>, a target linked to ${benefit}.`;

  let boxCls = "";
  let sentence2 = "";
  const lr = LAB_READY_OBS[poseId];
  const b2m = findBoltz2Match(tid, row.name);
  const mdStab = String(row.md_verdict || "").startsWith("STABLE");
  const mdMarg = String(row.md_verdict || "").startsWith("MARGINAL");
  const fmtPct = (p) => `${(Number(p) * 100).toFixed(1).replace(".", fr ? "," : ".")}${fr ? " %" : "%"}`;

  if (row.audit_verdict === "REJECTED_CLINICAL_SAFETY") {
    boxCls = "bad";
    sentence2 = fr
      ? "<strong>Statut : écarté par sécurité.</strong> Bien qu'il s'emboîte en 3D, l'audit pharmacologique déconseille ce composé pour un usage anti-âge (toxique, hormonal ou déjà connu sur cette cible)."
      : "<strong>Status: safety-excluded.</strong> Despite fitting in 3D, pharmacological review flags liabilities making it unsuitable for healthy-aging repurposing.";
  } else if (lr || (b2m && b2m.kind === "promoted")) {
    const pTxt = b2m ? fmtPct(b2m.item.p_bind) : "86,6 %";
    sentence2 = fr
      ? `<strong>Statut : prêt pour le laboratoire.</strong> Validé à 37 °C en eau, confirmé par Boltz-2 (${pTxt}) et vérifié sur la sécurité — il ne reste que la mesure expérimentale en labo (IC50) ; cela reste du stade pré-laboratoire.`
      : `<strong>Status: lab-ready.</strong> Stable in 37 °C water MD, confirmed by Boltz-2 (${pTxt}), and safety-cleared — ready for experimental IC50 bench validation (pre-lab stage).`;
  } else if (b2m && b2m.kind === "negative") {
    boxCls = "warn";
    sentence2 = fr
      ? `<strong>Statut : non confirmé par l'IA structurelle.</strong> Boltz-2 donne une probabilité faible (${fmtPct(b2m.item.p_bind)}), ce qui en fait probablement un faux positif du tri initial.`
      : `<strong>Status: unconfirmed by structural AI.</strong> Boltz-2 scored binding low (${fmtPct(b2m.item.p_bind)}), indicating a likely initial docking false positive.`;
  } else if (b2m && b2m.kind === "watchlist") {
    const missTxt = fr ? (b2m.item.missing_step_fr || "vérification finale") : (b2m.item.missing_step_en || "final check");
    sentence2 = fr
      ? `<strong>Potentiel confirmé à ce stade :</strong> Boltz-2 retient ce candidat (${fmtPct(b2m.item.p_bind)}). <strong>Prochaine étape :</strong> ${escHtml(missTxt)} avant toute validation en laboratoire.`
      : `<strong>Promising so far:</strong> Boltz-2 confirmed binding (${fmtPct(b2m.item.p_bind)}). <strong>Next step:</strong> ${escHtml(missTxt)} before wet-lab testing.`;
  } else if (mdStab) {
    sentence2 = fr
      ? `<strong>Potentiel en bonne voie :</strong> la molécule reste stable en simulation dans l'eau à 37 °C (RMSD ${row.md_rmsd_mean_A ?? "-"} Å). <strong>Prochaine étape :</strong> double-check IA Boltz-2 et audit de dosage avant test en labo.`
      : `<strong>Promising stability:</strong> remains stable in 37 °C water simulation (RMSD ${row.md_rmsd_mean_A ?? "-"} Å). <strong>Next step:</strong> Boltz-2 3D cross-check and dosing review before lab testing.`;
  } else if (mdMarg) {
    boxCls = "warn";
    sentence2 = fr
      ? `<strong>Résultat mitigé à 37 °C :</strong> tenue partielle en simulation dans l'eau (RMSD ${row.md_rmsd_mean_A ?? "-"} Å) ; à comparer à des pistes plus stables sur ${escHtml(gene)}.`
      : `<strong>Mixed 37 °C stability:</strong> partial pocket retention in water (RMSD ${row.md_rmsd_mean_A ?? "-"} Å); lower priority than fully stable hits on ${escHtml(gene)}.`;
  } else {
    sentence2 = fr
      ? "<strong>Piste prometteuse au tri initial :</strong> reste à vérifier qu'elle tient à température du corps (37 °C sur GPU) puis à la confirmer par l'IA Boltz-2 avant tout test en laboratoire."
      : "<strong>Early-stage 3D hit:</strong> next steps are a 37 °C body-temperature water simulation (GPU) and Boltz-2 confirmation before any lab test.";
  }

  return `<div class="pose-summary-box ${boxCls}"><div>${sentence1}</div><div style="margin-top:6px;color:var(--text-2);font-size:13.5px">${sentence2}</div></div>`;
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
    if (v.startsWith("STABLE")) { mdCardCls = "ok"; mdValTxt = fr ? "Stable en poche" : "Stable in pocket"; }
    else if (v.startsWith("MARGINAL")) { mdCardCls = "warn"; mdValTxt = fr ? "Tenue moyenne" : "Moderate hold"; }
    else { mdCardCls = "bad"; mdValTxt = fr ? "Instable" : "Unstable"; }
    mdSubTxt = `RMSD ${row.md_rmsd_mean_A ?? '-'} Å · ${row.md_persistence_pct ?? '-'}%`;
  }

  let auditBlock = "";
  if (row.audit_verdict) {
    const av = String(row.audit_verdict);
    const avLabel = av === "PROMISING_NOVEL" ? (fr ? "Prometteur" : "Promising") : (av === "REJECTED_CLINICAL_SAFETY" ? (fr ? "Rejet sécurité" : "Safety flag") : (fr ? "À approfondir" : "Needs data"));
    auditBlock = `<div class="pose-audit-box"><strong>${fr ? "Avis IA" : "AI Verdict"} · ${escHtml(avLabel)} :</strong> ${escHtml(row.audit_reason || '')}</div>`;
  }

  let labReadyBlock = "";
  const lr = LAB_READY_OBS[poseId];
  if (lr) {
    const lrStatus = fr ? lr.frStatus : lr.enStatus;
    const lrAssay = fr ? lr.frAssay : lr.enAssay;
    const pcLink = lr.pubchem ? `<a href="${escHtml(lr.pubchem)}" target="_blank" rel="noopener noreferrer">${fr ? "Fiche PubChem ↗" : "PubChem Vendors ↗"}</a>` : "";
    labReadyBlock = `<div class="pose-lab-box">
      <div class="pose-lab-head"><strong>🧪 ${fr ? "Prêt-à-la-paillasse" : "Wet-Lab Ready"}</strong><span class="badge">${escHtml(lrStatus)}</span></div>
      <div>${escHtml(lrAssay)}</div>
      <div class="pose-lab-links"><a href="results.html#lab-ready">${fr ? "Fiche complète &amp; Pack .zip →" : "Full candidate &amp; Pack .zip →"}</a>${pcLink}</div>
    </div>`;
  }

  const confSpan = confLabel ? ` | Conformation : <code>${escHtml(confLabel)}</code>` : "";
  const reps = Number(row.md_replicates || 1);
  const mdRunTxt = formatMdDuration(reps, row.md_ps || 50);
  const mdStdTxt = (reps > 1 && row.md_rmsd_std_A != null) ? ` ± ${row.md_rmsd_std_A}` : "";
  const mdDeTxt = (row.md_interaction_kcal != null) ? ` · ΔE OBC2 <code>${row.md_interaction_kcal} kcal/mol</code>` : "";
  const mdConfTxt = row.md_conformation ? ` · ${escHtml(row.md_conformation)}` : "";
  const mdLine = row.md_verdict
    ? `<br>${fr ? 'Validation GPU MD' : 'GPU MD'} (310 K, ${mdRunTxt}${mdConfTxt}, ${escHtml(row.md_platform || 'GPU')}) : <code>${escHtml(row.md_verdict)}</code> · RMSD <code>${row.md_rmsd_mean_A}${mdStdTxt} Å</code> · ${row.md_persistence_pct}%${mdDeTxt}`
    : '';
  const dossierBtn = (DATA.dossiers && DATA.dossiers[poseId])
    ? `<button type="button" class="btn-mini" onclick="openDossier('${escHtml(poseId)}')">${escHtml(t("btnReadDossier"))}</button>`
    : '';
  const lp = (DATA.lab_packs || []).find(x => x.target_id === tid);
  const packBtn = (lp && lp.zip_rel)
    ? `<a class="btn-mini" href="${escHtml(lp.zip_rel)}">📦 Lab Pack (.zip)</a>`
    : '';
  const legendHtml = fr
    ? `<span class="leg-item"><span class="leg-dot" style="background:#059669"></span>Vert : molécule</span><span class="leg-item"><span class="leg-dot" style="background:#EA580C"></span>Orange : cofacteur</span><span class="leg-item"><span class="leg-dot" style="background:#64748B"></span>Gris : enzyme</span>`
    : `<span class="leg-item"><span class="leg-dot" style="background:#059669"></span>Green: ligand</span><span class="leg-item"><span class="leg-dot" style="background:#EA580C"></span>Orange: cofactor</span><span class="leg-item"><span class="leg-dot" style="background:#64748B"></span>Gray: target</span>`;

  const summaryBoxHtml = buildPoseSummaryHtml(trg, row, poseId, fr);
  const phaseBadgeTxt = (row.phase && row.phase !== "-") ? formatPhaseLabel(row.phase, fr) : "-";

  document.getElementById("poseMeta").innerHTML = `
    <div class="pose-legend">${legendHtml}</div>
    <div class="pose-title-row">
      <strong>${escHtml(row.name)}</strong>
      <span class="badge">${escHtml(phaseBadgeTxt)}</span>
    </div>
    <div class="pose-cards">
      <div class="pose-card ok"><div class="pose-card-k">${fr ? "Accroche 3D" : "3D Binding"}</div><div class="pose-card-v">${escHtml(bindTxt)}</div><div class="pose-card-sub">${row.consensus_kcal ?? row.score_kcal} kcal/mol</div></div>
      <div class="pose-card"><div class="pose-card-k">${fr ? "Originalité" : "Novelty"}</div><div class="pose-card-v">${escHtml(novTxt)}</div><div class="pose-card-sub">Tanimoto ${tanim ?? '-'}</div></div>
      <div class="pose-card ${mdCardCls}"><div class="pose-card-k">${fr ? "Tenue 37 °C" : "37 °C Stability"}</div><div class="pose-card-v">${escHtml(mdValTxt)}</div><div class="pose-card-sub">${escHtml(mdSubTxt)}</div></div>
    </div>
    ${summaryBoxHtml}
    ${auditBlock}
    ${labReadyBlock}
    <div class="pose-actions">
      <button type="button" class="btn-mini" id="sharePoseBtn" onclick="sharePoseLink('${escHtml(tid)}','${escHtml(poseId)}')">${escHtml(t("btnSharePose"))}</button>
      ${dossierBtn}
      ${packBtn}
    </div>
    <details class="ed-accordion">
      <summary>${fr ? "Détails techniques &amp; SMILES" : "Technical details &amp; SMILES"}</summary>
      <div class="ed-acc-body">
        QED : <code>${row.qed ?? '-'}</code> | Contacts : <code>${row.contacts || '-'}</code> (${fr ? 'polaires' : 'polar'} : <code>${row.polar || '-'}</code>)${confSpan}<br>
        ${fr ? 'Résidus' : 'Residues'} : <code>${escHtml(row.residues || '-')}</code>
        ${mdLine}<br>
        SMILES : <code>${escHtml(row.smiles)}</code>
      </div>
    </details>`;
  if (fromUser && window.innerWidth <= 1000) {
    document.getElementById("viewerPanel")?.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function sharePoseLink(tid, poseId) {
  const url = `${getSiteBase()}/targets.html?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`;
  try {
    if (window.location.protocol === "http:" || window.location.protocol === "https:") {
      window.history.replaceState(null, "", `targets.html?target=${encodeURIComponent(tid)}&mol=${encodeURIComponent(poseId)}`);
    }
  } catch (_e) {}
  const btn = document.getElementById("sharePoseBtn");
  if (navigator.clipboard?.writeText) {
    navigator.clipboard.writeText(url).then(() => {
      if (btn) { btn.textContent = t("copied"); setTimeout(() => { btn.textContent = t("btnSharePose"); }, 1800); }
    });
  }
}

function renderBenchmarks() {
  const wrap = document.getElementById("benchmarksWrap");
  if (!wrap || !DATA) return;
  const fr = (activeLang === "fr");
  const byTid = new Map((DATA.targets || []).map(x => [x.target_id, x]));
  const liveOutcome = (tid, fallbackFr, fallbackEn) => {
    const trg = byTid.get(tid);
    if (!trg) return fr ? fallbackFr : fallbackEn;
    const dN = Number(trg.docked_count || 0).toLocaleString();
    const top = trg.top_clinical;
    if (top && top.name) {
      return `<strong>${escHtml(top.name)}</strong> · ${dN} ${fr ? "testées" : "tested"}`;
    }
    return `${dN} ${fr ? "testées" : "tested"}`;
  };
  const rows = [
    { tid: "15pgdh", target: "15-PGDH", pillar: fr ? "Régénération musculaire" : "Muscle regeneration", setup: "<code>9PFL / 9PFM</code> + <code>NAD+</code>", aurocVal: 0.7679, auroc: "<span class='badge ok'>0.7679 · PASS</span>", boltz: "SW033291: 93.6% · losmapimod: 86.6%", outcome: "<strong>losmapimod</strong> (Phase 3 · CAS 585543-15-3)" },
    { tid: "nlrp3", target: "NLRP3", pillar: fr ? "Inflammation chronique" : "Chronic inflammation", setup: "<code>7ALV / 7PZC</code> + <code>ADP</code>", aurocVal: 0.7192, auroc: "<span class='badge ok'>0.7192 · PASS</span>", boltz: "MCC950 (+ADP): 69.0%", outcome: liveOutcome("nlrp3", "Criblage actif", "Active sweep") },
    { tid: "cd38", target: "CD38", pillar: fr ? "Énergie cellulaire (NAD+)" : "Cellular energy (NAD+)", setup: "<code>4XJT+NA7 / 4XJS+HSX</code>", aurocVal: 0.7128, auroc: "<span class='badge ok'>0.7128 · PASS</span>", boltz: "78c: 87.8%", outcome: liveOutcome("cd38", "Criblage actif", "Active sweep") },
    { tid: "nnmt", target: "NNMT", pillar: fr ? "Métabolisme & NAD+" : "Metabolism & NAD+", setup: "<code>9GVW / 9GVM</code> + <code>SAH</code>", aurocVal: 0.8320, auroc: "<span class='badge ok'>0.8320 · PASS</span>", boltz: fr ? "En cours" : "Pending", outcome: liveOutcome("nnmt", "Criblage actif", "Active sweep") },
    { tid: "hsd11b1", target: "11β-HSD1", pillar: fr ? "Cortisol & stress" : "Cortisol & stress", setup: "<code>3TFQ / 2RBE</code> + <code>NADPH</code>", aurocVal: 0.8500, auroc: "<span class='badge ok'>0.8500 · PASS</span>", boltz: "CTRL 78.0%", outcome: liveOutcome("hsd11b1", "Criblage actif", "Active sweep") },
    { tid: "ephx2", target: "sEH (EPHX2)", pillar: fr ? "Inflammation vasculaire" : "Vascular inflammation", setup: "<code>8QZD / 8S77</code>", aurocVal: 0.7658, auroc: "<span class='badge ok'>0.7658 · PASS</span>", boltz: "Sorafenib: 83.3%", outcome: liveOutcome("ephx2", "Criblage actif", "Active sweep") },
    { tid: "maob", target: "MAO-B", pillar: fr ? "Vieillissement cérébral" : "Brain aging", setup: "<code>2V5Z + FAD / 9FJT</code>", aurocVal: 0.8550, auroc: "<span class='badge ok'>0.8550 · PASS</span>", boltz: "Safinamide: 87.9% · xaliproden: 62.7%", outcome: liveOutcome("maob", "Criblage actif", "Active sweep") },
    { tid: "rock2", target: "ROCK2", pillar: fr ? "Fibrose & vaisseaux" : "Fibrosis & vessels", setup: "<code>8X92 / 7JNT</code>", aurocVal: 0.7605, auroc: "<span class='badge ok'>0.7605 · PASS</span>", boltz: "KD025: 42.8%", outcome: liveOutcome("rock2", "Criblage actif", "Active sweep") },
    { tid: "sirt2", target: "SIRT2", pillar: fr ? "Neuroprotection" : "Neuroprotection", setup: "<code>4RMG / 5DY4</code> + <code>NAD+</code>", aurocVal: 0.6921, auroc: "<span class='badge bad'>0.6921 · BLOCKED</span>", boltz: "—", outcome: fr ? "Suspendue (&lt; 0,70)" : "Halted (&lt; 0.70)" },
    { tid: "cgas", target: "cGAS", pillar: fr ? "Inflammation sénescente" : "Inflammaging", setup: "<code>9ELX / 9MDC</code> + <code>Mn²⁺</code>", aurocVal: 0.6437, auroc: "<span class='badge bad'>0.6437 · BLOCKED</span>", boltz: "—", outcome: fr ? "Suspendue (poche ouverte)" : "Halted (open pocket)" },
    { tid: "usp7", target: "USP7", pillar: fr ? "Sénolytique" : "Senolytic", setup: "<code>5N9T / 6F5H</code>", aurocVal: 0.5464, auroc: "<span class='badge bad'>0.5464 · BLOCKED</span>", boltz: "—", outcome: fr ? "Suspendue (séparation faible)" : "Halted (weak separation)" }
  ];
  const packMapB = {};
  (DATA.lab_packs || []).forEach(lp => { packMapB[lp.target_id] = lp; });

  wrap.innerHTML = `
    <table style="min-width:720px">
      <thead>
        <tr>
          <th>${fr ? "Cible" : "Target"}</th>
          <th>${fr ? "Structure &amp; Cofacteur" : "Structure &amp; Cofactor"}</th>
          <th>${fr ? "Benchmark Vina (0,70)" : "Vina AUROC (0.70 gate)"}</th>
          <th>${fr ? "Étalon Boltz-2" : "Boltz-2 Control"}</th>
          <th>${fr ? "Piste actuelle &amp; Pack" : "Current Status &amp; Pack"}</th>
        </tr>
      </thead>
      <tbody>
        ${rows.map(r => {
          const pct = Math.max(4, Math.min(100, ((Number(r.aurocVal || 0.5) - 0.5) / 0.5) * 100));
          const badCls = Number(r.aurocVal || 0) < 0.70 ? "bad" : "";
          const lp = packMapB[r.tid];
          const lpBtn = lp ? ` <a class="btn-mini" style="margin-top:6px" href="${escHtml(lp.zip_rel)}">📦 .zip (${lp.size_kb} ${fr ? "Ko" : "KB"})</a>` : "";
          return `
          <tr>
            <td><strong>${escHtml(r.target)}</strong><div class="sub-mini">${r.pillar}</div></td>
            <td>${r.setup}</td>
            <td>
              <div class="auroc-cell">
                <div>${r.auroc}</div>
                <div class="auroc-bar" title="Scale 0.50 -> 1.00 | Gate 0.70"><div class="auroc-fill ${badCls}" style="width:${pct.toFixed(1)}%"></div><span class="auroc-tick"></span></div>
              </div>
            </td>
            <td>${escHtml(r.boltz)}</td>
            <td><div>${r.outcome}</div>${lpBtn}</td>
          </tr>`;
        }).join("")}
      </tbody>
    </table>`;
}

function onLangChanged() {
  if (!DATA) return;
  document.getElementById("updatedAt").textContent = t("updatedPrefix") + (DATA.generated_at_utc || "").replace("T"," ").slice(0,19) + " UTC";
  renderTabs();
  const curTarget = DATA.targets[activeTargetIdx];
  if (curTarget) {
    updateTargetHeader(curTarget);
    renderTable();
    if (selectedPoseId && DATA.poses[selectedPoseId]) showPose(curTarget.target_id, selectedPoseId, false);
  }
  renderBenchmarks();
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
  renderBenchmarks();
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


def _build_method_html() -> str:
    head = _render_head(
        "Method &amp; Scientific Rigor — OpenAgingLab",
        "5-step open drug repurposing workflow: existing catalog, Vina + Vinardo 3D docking, 37 °C OpenMM water simulations, Boltz-2 AI cross-checks, and CC0 1.0 Lab Packs.",
        "https://openaginglab.org/method.html",
        og_type="article",
        need_3dmol=False,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("method") + r"""
  <main class="wrap">
    <section class="page-head">
      <div>
        <h1 data-i18n-html="mTitle">Physics first. <em>AI verifies second.</em></h1>
        <p class="page-lead" data-i18n="mLead">Every molecule passes 5 independent physics, biology, and AI checks before a single euro is spent in a wet lab.</p>
      </div>
    </section>

    <section class="funnel-grid" aria-label="Discovery stages">
      <div class="funnel-step">
        <div class="funnel-num">01</div>
        <strong data-i18n="f1Title">Existing catalog</strong>
        <span data-i18n="f1Desc">We start from 9,537 supplements and drugs already tested in humans (OTC first, then pharmacy, then Phase 1–3) to avoid 10 years of trials and blocking patents.</span>
      </div>
      <div class="funnel-step">
        <div class="funnel-num">02</div>
        <strong data-i18n="f2Title">Distributed 3D screening</strong>
        <span data-i18n="f2Desc">Volunteer PCs test how each molecule fits the target protein (AutoDock Vina + Vinardo), only on targets verified at ≥ 70% simulator reliability.</span>
      </div>
      <div class="funnel-step">
        <div class="funnel-num">03</div>
        <strong data-i18n="f3Title">37 °C water stability</strong>
        <span data-i18n="f3Desc">Volunteer GPUs (OpenMM) test whether the molecule stays bound in body-temperature water across independent multi-nanosecond simulations.</span>
      </div>
      <div class="funnel-step">
        <div class="funnel-num">04</div>
        <strong data-i18n="f4Title">AI cross-check &amp; safety</strong>
        <span data-i18n="f4Desc">Boltz-2 re-predicts binding from scratch, then we audit human safety (heart, liver, realistic oral dose, and CAS catalog availability).</span>
      </div>
      <div class="funnel-step">
        <div class="funnel-num">05</div>
        <strong data-i18n="f5Title">Open lab dossier</strong>
        <span data-i18n="f5Desc">3D structures, test protocols, and transparent bench results published free in the public domain (CC0 1.0) for any partner lab.</span>
      </div>
    </section>

    <section class="sec-block">
      <div class="sec-head" style="margin-bottom:6px">
        <h2 class="sec-title" data-i18n="judgesTitle">How we prove our filter separates real hits from noise</h2>
      </div>
      <p class="sub" style="margin:0 0 14px" data-i18n="judgesSub">Five concrete benchmarks showing real actives retained, lead repurposing candidates promoted, and false positives caught.</p>
      <div class="tbl-card h-scroll">
        <table>
          <thead>
            <tr>
              <th data-i18n="thMol">Molecule (Target)</th>
              <th data-i18n="thRole">Clinical status</th>
              <th data-i18n="thBoltz">AI confirmation (Boltz-2)</th>
              <th data-i18n="thMd5">37 °C water stability</th>
              <th data-i18n="thStatus">Verdict</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>SW033291</strong> (15-PGDH)</td>
              <td data-i18n="rSw">Known real inhibitor (1.5 nM)</td>
              <td class="num" data-i18n="bSw">93.6% · ipTM 0.99</td>
              <td class="num" data-i18n="mSw">2.31 ± 0.25 Å · 100%</td>
              <td><span class="pill ok" data-i18n="vBench">Baseline validated</span></td>
            </tr>
            <tr>
              <td><strong>losmapimod</strong> (15-PGDH)</td>
              <td data-i18n="rLos">Phase 3 · CAS 585543-15-3</td>
              <td class="num" data-i18n="bLos">86.6% · ipTM 0.97</td>
              <td class="num" data-i18n="mLos">3×2 ns: 2.23 ± 0.12 Å</td>
              <td><span class="pill ok" data-i18n="vLab1">Lab-ready (#1)</span></td>
            </tr>
            <tr>
              <td><strong>MK-0557</strong> (EPHX2)</td>
              <td data-i18n="rMk">Phase 3 · CAS 328232-95-7</td>
              <td class="num" data-i18n="bMk">77.8% · ipTM 0.98</td>
              <td class="num" data-i18n="mMk">3×2 ns: 2.48 ± 0.44 Å</td>
              <td><span class="pill ok" data-i18n="vLab2">Lab-ready (#2)</span></td>
            </tr>
            <tr>
              <td><strong>VIBEGRON</strong> (EPHX2)</td>
              <td data-i18n="rVib">Approved · CAS 1190389-15-1</td>
              <td class="num" data-i18n="bVib">72.8% · ipTM 0.97</td>
              <td class="num" data-i18n="mVib">3×2 ns: 2.23 ± 0.55 Å</td>
              <td><span class="pill ok" data-i18n="vLab3">Lab-ready (#3)</span></td>
            </tr>
            <tr>
              <td><strong>filgotinib</strong> (15-PGDH)</td>
              <td data-i18n="rNeg">False positive caught</td>
              <td class="num" data-i18n="bNeg">31.1%</td>
              <td data-i18n="mNeg">3D-stable, caught by AI</td>
              <td><span class="pill warn" data-i18n="vSuperseded">Rejected</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="sec-block two-col">
      <div class="panel" style="margin-bottom:0">
        <h2 class="sec-title" style="font-size:23px;margin-bottom:8px" id="discTitle" data-i18n="discTitle">Why 3 out of 11 targets stay blocked</h2>
        <p class="sub" style="margin:0 0 12px" data-i18n="discDesc">Before volunteers spend compute, we test our 3D simulator blind on known real drugs versus matched decoys. If reliability falls below 70% (AUROC &lt; 0.70), the target stays blocked instead of wasting compute.</p>
        <a class="sec-link" href="targets.html#matrix" data-i18n="discLink">View full 11-target matrix →</a>
      </div>
      <div class="panel" style="margin-bottom:0">
        <h2 class="sec-title" style="font-size:23px;margin-bottom:8px" data-i18n="limTitle">What computers cannot prove alone</h2>
        <p class="sub" style="margin:0 0 12px" data-i18n="limDesc">Even 3×2 ns explicit-water simulations and Boltz-2 remain predictions — never clinical proof. Our immediate milestone is benchtop validation of our 3 lab-ready candidates: losmapimod (15-PGDH), MK-0557 (EPHX2), and VIBEGRON (EPHX2).</p>
        <a class="sec-link" href="results.html#wetlab" data-i18n="limLink">Open real-world lab tracker →</a>
      </div>
    </section>

    <section class="sec-block">
      <div class="sec-head">
        <h2 class="sec-title" style="font-size:24px" data-i18n="deepTitle">For researchers (technical details)</h2>
      </div>
      <details class="ed-accordion">
        <summary data-i18n="acc1Title">01 · What runs on contributor CPUs &amp; GPUs (CI re-verified)</summary>
        <div class="ed-acc-body" data-i18n-html="acc1Body">
          <strong>CPU (AutoDock Vina 1.2.7 + Vinardo):</strong> Multi-conformation docking across 9,537 accessible compounds — Priority #1 OTC supplements &amp; FDA GRAS bioactives (1,189), then Approved (2,281) &amp; Phase 1–3 human drugs (6,067), always leaving 2 cores free. Hits must clear the Q25 active affinity cutoff with ≥ 6 pocket contacts and ≥ 1 polar H-bond, and every hit is re-docked independently from scratch in GitHub Actions CI.<br><br>
          <strong>GPU (OpenMM 310 K):</strong> Runs on NVIDIA, AMD, or Apple Silicon GPUs, prioritizing OTC &amp; approved repurposing hits first and escalating from 50 ps triage to 3×2 ns explicit TIP3P water + 150 mM NaCl replicates with OBC2 MM-GBSA interaction energy and H-bond occupancy.
        </div>
      </details>
      <details class="ed-accordion">
        <summary data-i18n="acc2Title">02 · How AI agents work &amp; how new targets are selected</summary>
        <div class="ed-acc-body" data-i18n-html="acc2Body">
          AI agents collaborate via pure HTTP (<code>next_tasks.json</code> &amp; <code>join.txt</code>). Clinical &amp; OTC hits are audited for PubMed novelty, real oral bioavailability (%F / gut-liver first-pass metabolism), realistic human unbound <code>Cmax</code>/dose, chronic vs intermittent safety (<code>hERG</code>/DILI/selectivity), and CAS catalog availability.<br><br>
          Every candidate aging target must pass two independent trap reviews (filtering out cytotoxic targets like NAMPT or covalent traps like SARM1) plus a blind CI AUROC ≥ 0.70 benchmark before opening to distributed screening.
        </div>
      </details>
      <details class="ed-accordion">
        <summary data-i18n="acc3Title">03 · Validated (8), Blocked (3) &amp; Blacklisted (5) targets + raw reports</summary>
        <div class="ed-acc-body" data-i18n-html="acc3Body">
          <strong>Validated (8):</strong> <code>15-PGDH</code> (0.7679), <code>NLRP3</code> (0.7192), <code>CD38</code> (0.7128), <code>NNMT</code> (0.8320), <code>11β-HSD1</code> (0.8500), <code>sEH / EPHX2</code> (0.7658), <code>MAO-B</code> (0.8550), <code>ROCK2</code> (0.7605).<br>
          <strong>Blocked (3):</strong> <code>SIRT2</code> (0.6921), <code>cGAS</code> (0.6437), <code>USP7</code> (0.5464).<br>
          <strong>Blacklisted traps (5):</strong> <code>NAMPT</code> (cytotoxic), <code>SARM1</code> (0.0510), <code>IDO1</code> (0.6316), <code>GSK3B</code> (0.4715), <code>TYK2</code> (0.6947).<br><br>
          <strong>Raw validation reports on GitHub:</strong> <a href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3BC_boltz2_explicit5ns.md" target="_blank" rel="noopener noreferrer">Boltz-2 + explicit water MD report ↗</a> · <a href="https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md" target="_blank" rel="noopener noreferrer">Pre-wet-lab clinical audit report ↗</a>
        </div>
      </details>
    </section>

    <section class="sec-block" id="cite" style="margin-top:32px;margin-bottom:16px">
      <div class="two-col">
        <div class="panel" style="margin-bottom:0">
          <div class="sec-head" style="margin-bottom:8px">
            <h2 class="sec-title" style="font-size:23px" data-i18n="citeTitle">Cite OpenAgingLab</h2>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <a class="btn-mini" href="https://doi.org/10.5281/zenodo.25068724" target="_blank" rel="noopener noreferrer">DOI 10.5281/zenodo.25068724 ↗</a>
              <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock/blob/main/CITATION.cff" target="_blank" rel="noopener noreferrer">CITATION.cff ↗</a>
            </div>
          </div>
          <pre class="bib-pre" id="bibBlock">@software{OpenAgingLab_2026,
  title     = {OpenAgingLab: Distributed Physics &amp; AI Aging Drug Discovery},
  author    = {Robin Lespagnard and OpenAgingLab Contributors},
  year      = {2026},
  version   = {v1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25068724},
  url       = {https://doi.org/10.5281/zenodo.25068724},
  license   = {MIT (code) / CC0-1.0 (data)}
}</pre>
          <button type="button" class="btn-secondary" id="copyBibBtn" onclick="copyBibtex()" data-i18n="copyBib">Copy BibTeX</button>
        </div>

        <div class="panel" style="margin-bottom:0;display:flex;flex-direction:column;justify-content:space-between;gap:14px">
          <div>
            <h2 class="sec-title" style="font-size:23px;margin-bottom:8px" data-i18n="proposeTitle">Have an assay for an aging target?</h2>
            <p class="sub" style="margin:0 0 12px" data-i18n="proposeDesc">Send us a UniProt/PDB ID and 1–2 reference inhibitors. We run blind AUROC calibration and distributed virtual screening for free — academic labs keep full experimental leadership and open co-authorship.</p>
            <p class="sub-mini" style="margin:0" data-i18n="charterMini">Code MIT · Data &amp; structures CC0 1.0 · Zero patent claims · Open co-authorship.</p>
          </div>
          <div style="display:flex;gap:10px;flex-wrap:wrap">
            <a class="btn-primary" href="mailto:contact@openaginglab.org?subject=OpenAgingLab%20Target%20Proposal" data-i18n="proposeBtn">Propose a target (Email) →</a>
            <a class="btn-secondary" href="join.html" data-i18n="contribBtn">Contribute compute</a>
          </div>
        </div>
      </div>
    </section>

    <section class="sec-block" id="about" style="margin-bottom:16px">
      <div class="panel" style="margin-bottom:0">
        <h2 class="sec-title" style="font-size:23px;margin-bottom:10px" data-i18n="aboutTitle">About this initiative &amp; open licensing</h2>
        <p class="sub" style="margin:0 0 14px;line-height:1.65" data-i18n-html="aboutBodyHtml">OpenAgingLab is an independent citizen open-science initiative founded in <strong>Liège, Belgium</strong> by <strong>Robin Lespagnard</strong> (<a href="https://x.com/RobinLespagnard" target="_blank" rel="noopener noreferrer" style="color:var(--accent-dark);font-weight:600;text-decoration:none">@RobinLespagnard</a>), with zero commercial backing or patent claims. Software is licensed under <strong>MIT</strong>, and all molecular structures, 3D poses, Lab Packs, and negative benchmark data are released into the public domain under <strong>CC0 1.0</strong> — freely usable for university MSc/PhD projects, wet-lab assays, and co-authored publications without IP friction.</p>
        <div style="display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn-mini" href="mailto:contact@openaginglab.org">contact@openaginglab.org</a>
          <a class="btn-mini" href="https://x.com/RobinLespagnard" target="_blank" rel="noopener noreferrer">X (@RobinLespagnard) ↗</a>
          <a class="btn-mini" href="https://doi.org/10.5281/zenodo.25068724" target="_blank" rel="noopener noreferrer">Zenodo DOI 10.5281/zenodo.25068724 ↗</a>
          <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock" target="_blank" rel="noopener noreferrer">GitHub (@MrZaow/open-aging-dock) ↗</a>
          <a class="btn-mini" href="https://github.com/MrZaow/open-aging-dock/blob/main/CITATION.cff" target="_blank" rel="noopener noreferrer">CITATION.cff ↗</a>
        </div>
      </div>
    </section>

""" + _render_footer() + r"""
  </main>

<script>
""" + _COMMON_JS + r"""
const I18N = mergeI18n({
  en: {
    mTitle: "Physics first. <em>AI verifies second.</em>",
    mLead: "Every molecule passes 5 independent physics, biology, and AI checks before a single euro is spent in a wet lab.",
    f1Title: "Existing catalog",
    f1Desc: "We start from 9,537 supplements and drugs already tested in humans (OTC first, then pharmacy, then Phase 1–3) to avoid 10 years of trials and blocking patents.",
    f2Title: "Distributed 3D screening",
    f2Desc: "Volunteer PCs test how each molecule fits the target protein (AutoDock Vina + Vinardo), only on targets verified at ≥ 70% simulator reliability.",
    f3Title: "37 °C water stability",
    f3Desc: "Volunteer GPUs (OpenMM) test whether the molecule stays bound in body-temperature water across independent multi-nanosecond simulations.",
    f4Title: "AI cross-check & safety",
    f4Desc: "Boltz-2 re-predicts binding from scratch, then we audit human safety (heart, liver, realistic oral dose, and CAS catalog availability).",
    f5Title: "Open lab dossier",
    f5Desc: "3D structures, test protocols, and transparent bench results published free in the public domain (CC0 1.0) for any partner lab.",
    judgesTitle: "How we prove our filter separates real hits from noise",
    judgesSub: "Five concrete benchmarks showing real actives retained, lead repurposing candidates promoted, and false positives caught.",
    thMol: "Molecule (Target)",
    thRole: "Clinical status",
    thBoltz: "AI confirmation (Boltz-2)",
    thMd5: "37 °C water stability",
    thStatus: "Verdict",
    rSw: "Known real inhibitor (1.5 nM)",
    bSw: "93.6% · ipTM 0.99",
    mSw: "2.31 ± 0.25 Å · 100%",
    vBench: "Baseline validated",
    rLos: "Phase 3 · CAS 585543-15-3",
    bLos: "86.6% · ipTM 0.97",
    mLos: "3×2 ns: 2.23 ± 0.12 Å",
    vLab1: "Lab-ready (#1)",
    rMk: "Phase 3 · CAS 328232-95-7",
    bMk: "77.8% · ipTM 0.98",
    mMk: "3×2 ns: 2.48 ± 0.44 Å",
    vLab2: "Lab-ready (#2)",
    rVib: "Approved · CAS 1190389-15-1",
    bVib: "72.8% · ipTM 0.97",
    mVib: "3×2 ns: 2.23 ± 0.55 Å",
    vLab3: "Lab-ready (#3)",
    rNeg: "False positive caught",
    bNeg: "31.1%",
    mNeg: "3D-stable, caught by AI",
    vSuperseded: "Rejected",
    discTitle: "Why 3 out of 11 targets stay blocked",
    discDesc: "Before volunteers spend compute, we test our 3D simulator blind on known real drugs versus matched decoys. If reliability falls below 70% (AUROC < 0.70), the target stays blocked instead of wasting compute.",
    discLink: "View full 11-target matrix →",
    limTitle: "What computers cannot prove alone",
    limDesc: "Even 3×2 ns explicit-water simulations and Boltz-2 remain predictions — never clinical proof. Our immediate milestone is benchtop validation of our 3 lab-ready candidates: losmapimod (15-PGDH), MK-0557 (EPHX2), and VIBEGRON (EPHX2).",
    limLink: "Open real-world lab tracker →",
    deepTitle: "For researchers (technical details)",
    acc1Title: "01 · What runs on contributor CPUs & GPUs (CI re-verified)",
    acc1Body: "<strong>CPU (AutoDock Vina 1.2.7 + Vinardo):</strong> Multi-conformation docking across 9,537 accessible compounds — Priority #1 OTC supplements &amp; FDA GRAS bioactives (1,189), then Approved (2,281) &amp; Phase 1–3 human drugs (6,067), always leaving 2 cores free. Hits must clear the Q25 active affinity cutoff with ≥ 6 pocket contacts and ≥ 1 polar H-bond, and every hit is re-docked independently from scratch in GitHub Actions CI.<br><br><strong>GPU (OpenMM 310 K):</strong> Runs on NVIDIA, AMD, or Apple Silicon GPUs, prioritizing OTC &amp; approved repurposing hits first and escalating from 50 ps triage to 3×2 ns explicit TIP3P water + 150 mM NaCl replicates with OBC2 MM-GBSA interaction energy and H-bond occupancy.",
    acc2Title: "02 · How AI agents work & how new targets are selected",
    acc2Body: "AI agents collaborate via pure HTTP (<code>next_tasks.json</code> &amp; <code>join.txt</code>). Clinical &amp; OTC hits are audited for PubMed novelty, real oral bioavailability (%F / gut-liver first-pass metabolism), realistic human unbound <code>Cmax</code>/dose, chronic vs intermittent safety (<code>hERG</code>/DILI/selectivity), and CAS catalog availability.<br><br>Every candidate aging target must pass two independent trap reviews (filtering out cytotoxic targets like NAMPT or covalent traps like SARM1) plus a blind CI AUROC ≥ 0.70 benchmark before opening to distributed screening.",
    acc3Title: "03 · Validated (8), Blocked (3) & Blacklisted (5) targets + raw reports",
    acc3Body: "<strong>Validated (8):</strong> <code>15-PGDH</code> (0.7679), <code>NLRP3</code> (0.7192), <code>CD38</code> (0.7128), <code>NNMT</code> (0.8320), <code>11β-HSD1</code> (0.8500), <code>sEH / EPHX2</code> (0.7658), <code>MAO-B</code> (0.8550), <code>ROCK2</code> (0.7605).<br><strong>Blocked (3):</strong> <code>SIRT2</code> (0.6921), <code>cGAS</code> (0.6437), <code>USP7</code> (0.5464).<br><strong>Blacklisted traps (5):</strong> <code>NAMPT</code> (cytotoxic), <code>SARM1</code> (0.0510), <code>IDO1</code> (0.6316), <code>GSK3B</code> (0.4715), <code>TYK2</code> (0.6947).<br><br><strong>Raw validation reports on GitHub:</strong> <a href='https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3BC_boltz2_explicit5ns.md' target='_blank' rel='noopener noreferrer'>Boltz-2 + explicit water MD report ↗</a> · <a href='https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md' target='_blank' rel='noopener noreferrer'>Pre-wet-lab clinical audit report ↗</a>",
    citeTitle: "Cite OpenAgingLab",
    copyBib: "Copy BibTeX",
    proposeTitle: "Have an assay for an aging target?",
    proposeDesc: "Send us a UniProt/PDB ID and 1–2 reference inhibitors. We run blind AUROC calibration and distributed virtual screening for free — academic labs keep full experimental leadership and open co-authorship.",
    charterMini: "Code MIT · Data & structures CC0 1.0 · Zero patent claims · Open co-authorship.",
    proposeBtn: "Propose a target (Email) →",
    contribBtn: "Contribute compute",
    aboutTitle: "About this initiative & open licensing",
    aboutBodyHtml: "OpenAgingLab is an independent citizen open-science initiative founded in <strong>Liège, Belgium</strong> by <strong>Robin Lespagnard</strong> (<a href='https://x.com/RobinLespagnard' target='_blank' rel='noopener noreferrer' style='color:var(--accent-dark);font-weight:600;text-decoration:none'>@RobinLespagnard</a>), with zero commercial backing or patent claims. Software is licensed under <strong>MIT</strong>, and all molecular structures, 3D poses, Lab Packs, and negative benchmark data are released into the public domain under <strong>CC0 1.0</strong> — freely usable for university MSc/PhD projects, wet-lab assays, and co-authored publications without IP friction."
  },
  fr: {
    mTitle: "La physique d'abord. <em>L'IA vérifie ensuite.</em>",
    mLead: "Chaque molécule franchit 5 étapes indépendantes de physique, de biologie et d'IA avant la moindre dépense en laboratoire.",
    f1Title: "Catalogue existant",
    f1Desc: "On part de 9 537 compléments et médicaments déjà testés chez l'humain (libre-service d'abord, puis pharmacie, puis Phase 1–3) pour éviter 10 ans d'essais et les brevets bloquants.",
    f2Title: "Tri 3D distribué",
    f2Desc: "Les PC volontaires testent comment chaque molécule s'emboîte dans la protéine cible (AutoDock Vina + Vinardo), uniquement sur des cibles fiables à ≥ 70 %.",
    f3Title: "Stabilité dans l'eau à 37 °C",
    f3Desc: "Les cartes graphiques (OpenMM) vérifient que la molécule reste accrochée dans les conditions réelles du corps humain, sur plusieurs simulations indépendantes.",
    f4Title: "Contre-vérification IA & sécurité",
    f4Desc: "L'IA Boltz-2 recalcule la liaison de zéro, puis on vérifie la sécurité humaine (cœur, foie, dose orale réaliste et disponibilité fournisseur CAS).",
    f5Title: "Dossier ouvert pour le labo",
    f5Desc: "Tout est publié gratuitement dans le domaine public (CC0 1.0) : structures 3D, protocole d'essai et suivi transparent des tests réels.",
    judgesTitle: "Comment on prouve que notre filtre trie juste",
    judgesSub: "Cinq cas concrets montrant les vrais inhibiteurs reconnus, nos trois pistes prêtes pour la paillasse et les faux positifs écartés.",
    thMol: "Molécule (Cible)",
    thRole: "Statut clinique",
    thBoltz: "Confirmation IA (Boltz-2)",
    thMd5: "Stabilité à 37 °C (eau)",
    thStatus: "Verdict",
    rSw: "Vrai inhibiteur connu (1,5 nM)",
    bSw: "93,6 % · ipTM 0,99",
    mSw: "2,31 ± 0,25 Å · 100 %",
    vBench: "Référence validée",
    rLos: "Phase 3 · CAS 585543-15-3",
    bLos: "86,6 % · ipTM 0,97",
    mLos: "3×2 ns : 2,23 ± 0,12 Å",
    vLab1: "Prêt labo (#1)",
    rMk: "Phase 3 · CAS 328232-95-7",
    bMk: "77,8 % · ipTM 0,98",
    mMk: "3×2 ns : 2,48 ± 0,44 Å",
    vLab2: "Prêt labo (#2)",
    rVib: "Pharmacie · CAS 1190389-15-1",
    bVib: "72,8 % · ipTM 0,97",
    mVib: "3×2 ns : 2,23 ± 0,55 Å",
    vLab3: "Prêt labo (#3)",
    rNeg: "Faux positif démasqué",
    bNeg: "31,1 %",
    mNeg: "Stable en 3D, recalé par l'IA",
    vSuperseded: "Rejeté",
    discTitle: "Pourquoi 3 cibles sur 11 restent bloquées",
    discDesc: "Avant de lancer les PC volontaires, on teste notre simulateur 3D à l'aveugle sur de vrais médicaments connus face à des leurres. S'il n'atteint pas 70 % de fiabilité, on bloque la cible au lieu de gaspiller du calcul.",
    discLink: "Voir la matrice des 11 cibles →",
    limTitle: "Ce que l'ordinateur seul ne prouve pas",
    limDesc: "Même des simulations dans l'eau sur 3×2 ns et Boltz-2 restent des prédictions, jamais une preuve clinique. Notre prochaine étape est le test réel en laboratoire de nos 3 candidats prêts : losmapimod (15-PGDH), MK-0557 (EPHX2) et VIBEGRON (EPHX2).",
    limLink: "Ouvrir le suivi des tests labo →",
    deepTitle: "Pour les chercheurs (détails techniques)",
    acc1Title: "01 · Ce qui tourne sur les CPU & GPU contributeurs (re-vérifié en CI)",
    acc1Body: "<strong>CPU (AutoDock Vina 1.2.7 + Vinardo) :</strong> Docking multi-conformations des 9 537 molécules accessibles — Priorité n°1 compléments &amp; bioactifs GRAS libre-service (1 189), puis médicaments approuvés (2 281) &amp; Phase 1–3 (6 067), en laissant toujours 2 cœurs libres. Chaque piste doit dépasser le seuil Q25 et est re-dockée de zéro en CI.<br><br><strong>GPU (OpenMM 310 K) :</strong> Sur NVIDIA, AMD ou Apple Silicon, priorité aux compléments &amp; médicaments approuvés avec escalade de 50 ps vers 3×2 ns en eau explicite TIP3P + NaCl 150 mM et MM-GBSA (OBC2).",
    acc2Title: "02 · Comment travaillent les agents IA & comment on choisit une cible",
    acc2Body: "Les agents collaborent en pur HTTP (<code>next_tasks.json</code> &amp; <code>join.txt</code>). Chaque piste clinique ou complément est auditée sur la nouveauté PubMed, la biodisponibilité orale réelle (%F, premier passage hépatique), le réalisme dose / <code>Cmax</code> humain, la tolérance en usage chronique vs cure courte (<code>hERG</code>/DILI/sélectivité) et l'accès fournisseur CAS.<br><br>Toute nouvelle protéine cible exige deux revues indépendantes (écartant les pièges cytotoxiques comme NAMPT ou covalents comme SARM1) puis un test en aveugle AUROC ≥ 0,70 avant d'être ouverte au criblage.",
    acc3Title: "03 · Liste des cibles validées (8), bloquées (3) & écartées (5) + rapports",
    acc3Body: "<strong>Validées (8) :</strong> <code>15-PGDH</code> (0,7679), <code>NLRP3</code> (0,7192), <code>CD38</code> (0,7128), <code>NNMT</code> (0,8320), <code>11β-HSD1</code> (0,8500), <code>sEH / EPHX2</code> (0,7658), <code>MAO-B</code> (0,8550), <code>ROCK2</code> (0,7605).<br><strong>Bloquées (3) :</strong> <code>SIRT2</code> (0,6921), <code>cGAS</code> (0,6437), <code>USP7</code> (0,5464).<br><strong>Écartées (5) :</strong> <code>NAMPT</code> (cytotoxique), <code>SARM1</code> (0,0510), <code>IDO1</code> (0,6316), <code>GSK3B</code> (0,4715), <code>TYK2</code> (0,6947).<br><br><strong>Rapports bruts sur GitHub :</strong> <a href='https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3BC_boltz2_explicit5ns.md' target='_blank' rel='noopener noreferrer'>Rapport Boltz-2 + dynamique eau explicite ↗</a> · <a href='https://github.com/MrZaow/open-aging-dock/blob/main/dossiers/_RAPPORT_niveau3A_pre_wetlab.md' target='_blank' rel='noopener noreferrer'>Rapport d'audit clinique pré-labo ↗</a>",
    citeTitle: "Citer OpenAgingLab",
    copyBib: "Copier BibTeX",
    proposeTitle: "Vous avez un essai sur une protéine du vieillissement ?",
    proposeDesc: "Envoyez-nous un ID UniProt/PDB et 1–2 inhibiteurs étalons. Nous lançons gratuitement la calibration AUROC et le criblage — le labo partenaire garde le leadership expérimental et le co-autorat.",
    charterMini: "Code MIT · Données & structures CC0 1.0 · Zéro brevet · Co-autorat ouvert.",
    proposeBtn: "Proposer une cible (Email) →",
    contribBtn: "Contribuer au calcul",
    aboutTitle: "À propos de l'initiative & licences ouvertes",
    aboutBodyHtml: "OpenAgingLab est une initiative citoyenne et indépendante de science ouverte fondée à <strong>Liège (Belgique)</strong> par <strong>Robin Lespagnard</strong> (<a href='https://x.com/RobinLespagnard' target='_blank' rel='noopener noreferrer' style='color:var(--accent-dark);font-weight:600;text-decoration:none'>@RobinLespagnard</a>), sans financement commercial ni conflit d'intérêt. Le code est publié sous licence <strong>MIT</strong>, et toutes les structures moléculaires, poses 3D, Packs Labo et résultats négatifs sont versés dans le domaine public (<strong>CC0 1.0</strong>) — librement utilisables par les universités (mémoires, thèses, essais paillasse, co-publications) sans aucun blocage de propriété intellectuelle."
  }
});

function copyBibtex() {
  const txt = document.getElementById("bibBlock")?.textContent || "";
  const btn = document.getElementById("copyBibBtn");
  if (!txt || !navigator.clipboard?.writeText) return;
  navigator.clipboard.writeText(txt).then(() => {
    if (btn) {
      btn.textContent = t("copied");
      setTimeout(() => { btn.textContent = t("copyBib"); }, 1600);
    }
  }).catch(() => {});
}

function onLangChanged() {
  if (DATA && DATA.summary) {
    const s = DATA.summary;
    const nVal = s.targets_validated || 8;
    const nTot = s.targets_total || 11;
    const nBlk = Math.max(0, nTot - nVal);
    const el = document.getElementById("discTitle");
    if (el) {
      el.textContent = activeLang === "fr"
        ? `Pourquoi ${nBlk} cibles sur ${nTot} restent bloquées`
        : `Why ${nBlk} out of ${nTot} targets stay blocked`;
    }
  }
}

window.addEventListener("DOMContentLoaded", () => {
  applyStaticI18n();
  onLangChanged();
});
</script>
</body>
</html>"""


def _build_join_html() -> str:
    head = _render_head(
        "Contribute — OpenAgingLab",
        "Contribute CPU, GPU, or AI research in one paste — your AI assistant adapts to your language and asks what you want to share.",
        "https://openaginglab.org/join.html",
        og_type="website",
        need_3dmol=False,
        redirect_query=False,
    )
    return head + "\n<body>\n" + _render_nav("join") + r"""
  <main class="wrap">
    <section class="page-head">
      <div>
        <h1 data-i18n-html="jTitle">Lend compute or AI research to <em>longevity science.</em></h1>
        <p class="page-lead" data-i18n="jLead">No account needed. Copy one sentence into your AI assistant: it guides you to share your CPU, your GPU, your AI, or any mix.</p>
      </div>
      <button type="button" class="live-pill" id="livePill" onclick="toggleLivePanel()">
        <span class="live-dot idle" id="liveDot"></span>
        <span id="livePillText">Connecting…</span>
      </button>
    </section>

    <div class="live-panel" id="liveNodesPanel">
      <div class="live-panel-head">
        <strong style="font-size:15px" data-i18n="liveHead">Active contributors (last 20 min)</strong>
        <span class="sub" id="livePanelSummary"></span>
      </div>
      <div class="h-scroll">
        <table>
          <thead>
            <tr>
              <th data-i18n="colContrib">Contributor</th>
              <th data-i18n="colMode">Mode</th>
              <th class="col-hide-md" data-i18n="colMachine">Machine / Model</th>
              <th data-i18n="colWork">Active target</th>
              <th class="col-hide-md" data-i18n="colSession">Session</th>
              <th data-i18n="colLastSeen">Last seen</th>
            </tr>
          </thead>
          <tbody id="liveNodesBody"></tbody>
        </table>
      </div>
    </div>

    <section class="join-card">
      <p class="join-intro" data-i18n-html="joinIntroHtml">Paste this into <strong>Claude Code</strong>, <strong>Codex</strong>, <strong>Antigravity</strong>, <strong>Cursor</strong>, <strong>ChatGPT</strong>, or <strong>Gemini</strong>. It will ask whether you want to lend your <strong>CPU</strong>, your <strong>GPU</strong>, your <strong>AI</strong>, or a mix.</p>
      <div class="hero-cmd-bar">
        <div class="hero-cmd-text" id="joinCmd"></div>
        <button type="button" class="hero-cmd-btn" id="copyBtn" onclick="copyJoinCmd()" data-i18n="copyBtn">Copy</button>
      </div>

      <div class="join-preset-row">
        <span class="join-preset-label" data-i18n="presetLabel">Pre-select (optional):</span>
        <button type="button" class="res-chip" data-res="cpu" onclick="toggleJoinRes('cpu')">CPU</button>
        <button type="button" class="res-chip" data-res="gpu" onclick="toggleJoinRes('gpu')">GPU</button>
        <button type="button" class="res-chip" data-res="ai" onclick="toggleJoinRes('ai')" data-i18n="chipAi">AI</button>
        <select class="opt-select" id="joinLevelSelect" onchange="renderJoinBox()" aria-label="Intensity" style="display:none">
          <option value="light" data-i18n="optLvlLight">Light (25%)</option>
          <option value="balanced" selected data-i18n="optLvlBalanced">Balanced (50%)</option>
          <option value="max" data-i18n="optLvlMax">Max (80%)</option>
        </select>
        <input type="text" class="handle-input" id="joinHandle" maxlength="32" data-i18n-placeholder="handlePlaceholder" placeholder="Nickname or @GitHub (optional)" oninput="renderJoinBox()" />
        <a class="sec-link" href="join.txt" target="_blank" style="margin-left:auto;font-size:13.5px" data-i18n="guideLink">Full guide (join.txt) ↗</a>
      </div>

      <details class="ed-accordion" style="margin-top:14px" id="manualCliDetails">
        <summary data-i18n="manualCliTitle">No AI assistant? Run manually from a terminal</summary>
        <div class="ed-acc-body">
          <div class="hero-cmd-bar">
            <div class="hero-cmd-text" id="manualCliCmd"></div>
            <button type="button" class="hero-cmd-btn" id="copyCliBtn" onclick="copyManualCli()" data-i18n="copyBtn">Copy</button>
          </div>
          <div style="margin-top:10px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
            <span class="sub-mini" id="osSwitchWrap"></span>
            <span class="sub-mini" data-i18n="manualCliHint">Leaves 2 CPU cores free · Ctrl+C anytime to stop.</span>
          </div>
        </div>
      </details>
    </section>

    <section class="reassure-3">
      <div class="reassure-card">
        <h3 data-i18n="r1Title">CPU — 3D Screening</h3>
        <p data-i18n="r1Desc">Tests how 9,537 existing supplements &amp; drugs fit our aging targets with AutoDock Vina. Leaves 2 cores free at low OS priority.</p>
      </div>
      <div class="reassure-card">
        <h3 data-i18n="r2Title">GPU — 37 °C Water Stability</h3>
        <p data-i18n="r2Desc">Checks whether top hits stay bound at body temperature in OpenMM water simulations (NVIDIA, AMD, or Apple Silicon).</p>
      </div>
      <div class="reassure-card">
        <h3 data-i18n="r3Title">AI — Safety &amp; Literature</h3>
        <p data-i18n="r3Desc">Audits PubMed novelty, oral bioavailability, clinical safety &amp; CAS availability — 100% web, zero local install.</p>
      </div>
    </section>

    <div class="trust-strip" data-i18n-html="trustStripHtml"><strong>Safe by default:</strong> zero sign-up, never touches personal files, stops anytime cleanly on <code>Ctrl+C</code>, and every promising hit is independently re-verified from scratch on our cloud servers before publication.</div>

    <section class="sec-block" style="margin-bottom:16px">
      <div class="sec-head">
        <h2 class="sec-title" data-i18n="lbTitle">Contributor Leaderboard</h2>
        <span class="sub" id="lbSummary"></span>
      </div>
      <div class="tbl-card h-scroll">
        <table>
          <thead>
            <tr>
              <th style="width:52px">#</th>
              <th data-i18n="colContrib">Contributor</th>
              <th data-i18n="colMode">Mode</th>
              <th class="col-hide-md" data-i18n="colCores">Machine / Cores</th>
              <th data-i18n="colContribs">Contributions (CPU · GPU · AI)</th>
              <th data-i18n="colPoints">Points</th>
              <th class="col-hide-md" data-i18n="colLastSeen">Last seen</th>
            </tr>
          </thead>
          <tbody id="leaderboardBody"></tbody>
        </table>
      </div>
    </section>

""" + _render_footer() + r"""
  </main>

<script>
""" + _COMMON_JS + r"""
const selectedRes = { cpu: false, gpu: false, ai: false };
let detectedOs = /Windows/i.test(navigator.userAgent || "") ? "win" : "unix";
let lastLeaderboard = null;
let lastLiveStatus = null;

const I18N = mergeI18n({
  en: {
    jTitle: "Lend compute or AI research to <em>longevity science.</em>",
    jLead: "No account needed. Copy one sentence into your AI assistant: it guides you to share your CPU, your GPU, your AI, or any mix.",
    joinIntroHtml: "Paste this into <strong>Claude Code</strong>, <strong>Codex</strong>, <strong>Antigravity</strong>, <strong>Cursor</strong>, <strong>ChatGPT</strong>, or <strong>Gemini</strong>. It will ask whether you want to lend your <strong>CPU</strong>, your <strong>GPU</strong>, your <strong>AI</strong>, or a mix.",
    copyBtn: "Copy",
    presetLabel: "Pre-select (optional):",
    chipAi: "AI",
    optLvlLight: "Light (25%)",
    optLvlBalanced: "Balanced (50%)",
    optLvlMax: "Max (80%)",
    handlePlaceholder: "Nickname or @GitHub (optional)",
    guideLink: "Full guide (join.txt) ↗",
    manualCliTitle: "No AI assistant? Run manually from a terminal",
    manualCliHint: "Leaves 2 CPU cores free · Ctrl+C anytime to stop.",
    detectedWin: "Windows",
    switchToUnix: "Switch to Mac/Linux",
    detectedUnix: "Mac / Linux",
    switchToWin: "Switch to Windows",
    r1Title: "CPU — 3D Screening",
    r1Desc: "Tests how 9,537 existing supplements & drugs fit our aging targets with AutoDock Vina. Leaves 2 cores free at low OS priority.",
    r2Title: "GPU — 37 °C Water Stability",
    r2Desc: "Checks whether top hits stay bound at body temperature in OpenMM water simulations (NVIDIA, AMD, or Apple Silicon).",
    r3Title: "AI — Safety & Literature",
    r3Desc: "Audits PubMed novelty, oral bioavailability, clinical safety & CAS availability — 100% web, zero local install.",
    trustStripHtml: "<strong>Safe by default:</strong> zero sign-up, never touches personal files, stops anytime cleanly on <code>Ctrl+C</code>, and every promising hit is independently re-verified from scratch on our cloud servers before publication.",
    liveHead: "Active contributors (last 20 min)",
    colContrib: "Contributor",
    colMode: "Mode",
    colMachine: "Machine / Model",
    colWork: "Active target",
    colSession: "Session",
    colLastSeen: "Last seen",
    colCores: "Machine / Cores",
    colContribs: "Contributions (CPU · GPU · AI)",
    colPoints: "Points",
    lbTitle: "Contributor Leaderboard",
    lbEmptyRow: "No contributors recorded yet.",
    onlineLabel: "Online",
    deskOffline: "Server offline",
    deskUnavail: "Live status unavailable",
    zeroActivePill: "Open network · Ready for your PC or AI agent",
    zeroActiveSub: "No contributor seen in the last 20 minutes",
    zeroActiveRow: "No active PC or AI agent right now. Copy the prompt above to join."
  },
  fr: {
    jTitle: "Prêtez votre puissance de calcul ou votre IA à la <em>recherche longévité.</em>",
    jLead: "Aucun compte requis. Collez une phrase dans votre assistant IA : il vous guide pour prêter votre CPU, votre GPU, votre IA, ou une combinaison.",
    joinIntroHtml: "Collez cette phrase dans <strong>Claude Code</strong>, <strong>Codex</strong>, <strong>Antigravity</strong>, <strong>Cursor</strong>, <strong>ChatGPT</strong> ou <strong>Gemini</strong>. Il vous demandera ce que vous souhaitez prêter : <strong>CPU</strong>, <strong>GPU</strong>, <strong>IA</strong>, ou un mix.",
    copyBtn: "Copier",
    presetLabel: "Pré-choisir (optionnel) :",
    chipAi: "IA",
    optLvlLight: "Doux (25 %)",
    optLvlBalanced: "Équilibré (50 %)",
    optLvlMax: "Max (80 %)",
    handlePlaceholder: "Pseudo ou @GitHub (optionnel)",
    guideLink: "Guide complet (join.txt) ↗",
    manualCliTitle: "Pas d'assistant IA ? Lancer manuellement en terminal",
    manualCliHint: "Laisse 2 cœurs CPU libres · Ctrl+C pour arrêter à tout moment.",
    detectedWin: "Windows",
    switchToUnix: "Passer sur Mac/Linux",
    detectedUnix: "Mac / Linux",
    switchToWin: "Passer sur Windows",
    r1Title: "CPU — Tri 3D",
    r1Desc: "Teste comment 9 537 compléments et médicaments existants s'emboîtent dans nos cibles avec AutoDock Vina. Laisse 2 cœurs libres.",
    r2Title: "GPU — Stabilité à 37 °C",
    r2Desc: "Vérifie dans l'eau à température du corps (OpenMM) si les meilleurs candidats restent bien accrochés (NVIDIA, AMD, Apple Silicon).",
    r3Title: "IA — Sécurité & littérature",
    r3Desc: "Vérifie les études PubMed, l'absorption orale, la sécurité humaine et l'accès fournisseur CAS — 100 % web, zéro installation.",
    trustStripHtml: "<strong>Sûr par défaut :</strong> aucun compte requis, ne touche jamais à vos fichiers, arrêt propre avec <code>Ctrl+C</code>, et chaque piste prometteuse est re-vérifiée de zéro sur nos serveurs avant publication.",
    liveHead: "Contributeurs actifs (20 dernières min)",
    colContrib: "Contributeur",
    colMode: "Mode",
    colMachine: "Machine / Modèle",
    colWork: "Cible en cours",
    colSession: "Session",
    colLastSeen: "Dernier signal",
    colCores: "Machine / Cœurs",
    colContribs: "Contributions (CPU · GPU · IA)",
    colPoints: "Points",
    lbTitle: "Classement des contributeurs",
    lbEmptyRow: "Aucun contributeur enregistré pour l'instant.",
    onlineLabel: "En ligne",
    deskOffline: "Serveur hors-ligne",
    deskUnavail: "Statut en direct indisponible",
    zeroActivePill: "Réseau ouvert · Prêt pour votre PC ou agent IA",
    zeroActiveSub: "Aucun contributeur détecté ces 20 dernières minutes",
    zeroActiveRow: "Aucun PC ou agent actif en ce moment. Copiez la phrase ci-dessus pour participer."
  }
});

function toggleJoinOs() {
  detectedOs = (detectedOs === "win") ? "unix" : "win";
  renderJoinBox();
}

function toggleJoinRes(key) {
  if (key in selectedRes) {
    selectedRes[key] = !selectedRes[key];
    renderJoinBox();
  }
}

function toggleLivePanel() {
  document.getElementById("liveNodesPanel")?.classList.toggle("open");
}

function renderJoinBox() {
  const base = getSiteBase();
  const fr = (activeLang === "fr");
  const handle = sanitizeHandle(document.getElementById("joinHandle")?.value || "");
  const lvlSel = document.getElementById("joinLevelSelect");
  const lvl = lvlSel ? lvlSel.value : "balanced";
  const hasHardware = Boolean(selectedRes.cpu || selectedRes.gpu);
  if (lvlSel) lvlSel.style.display = hasHardware ? "inline-block" : "none";

  document.querySelectorAll(".res-chip[data-res]").forEach(el => {
    const k = el.getAttribute("data-res");
    el.classList.toggle("active", Boolean(selectedRes[k]));
  });

  const resNames = [];
  if (selectedRes.cpu) resNames.push("CPU");
  if (selectedRes.gpu) resNames.push("GPU");
  if (selectedRes.ai) resNames.push(fr ? "IA" : "AI");

  const details = [];
  if (resNames.length) {
    if (selectedRes.ai && !selectedRes.cpu && !selectedRes.gpu) {
      details.push(fr ? "IA seule" : "AI only");
    } else {
      details.push(resNames.join(" + "));
    }
  }
  if (hasHardware) {
    const lvlMapFr = { light: "Doux 25 %", balanced: "Équilibré 50 %", max: "Max 80 %" };
    const lvlMapEn = { light: "Light 25%", balanced: "Balanced 50%", max: "Max 80%" };
    details.push((fr ? lvlMapFr : lvlMapEn)[lvl] || (fr ? "Équilibré 50 %" : "Balanced 50%"));
  }
  if (handle) details.push(fr ? `Pseudo : ${handle}` : `Handle: ${handle}`);

  const aiPrompt = fr
    ? (details.length
        ? `Lis ${base}/join.txt et guide-moi en français pour contribuer (${details.join(" · ")}).`
        : `Lis ${base}/join.txt et guide-moi en français pour contribuer à OpenAgingLab.`)
    : (details.length
        ? `Read ${base}/join.txt and guide me in English to contribute (${details.join(" · ")}).`
        : `Read ${base}/join.txt and guide me in English to contribute to OpenAgingLab.`);

  const joinCmdEl = document.getElementById("joinCmd");
  if (joinCmdEl) joinCmdEl.textContent = aiPrompt;

  const cpuOnly = selectedRes.cpu && !selectedRes.gpu;
  const gpuOnly = selectedRes.gpu && !selectedRes.cpu;
  let cliCmd = "";
  const osWrap = document.getElementById("osSwitchWrap");
  if (detectedOs === "win") {
    const psVars = [];
    if (lvl !== "balanced") psVars.push(`$env:OAD_LEVEL="${lvl}"`);
    if (cpuOnly) psVars.push(`$env:OAD_NO_GPU="1"`);
    else if (gpuOnly) psVars.push(`$env:OAD_MODE="gpu"`);
    if (handle) psVars.push(`$env:OAD_NODE="${handle}"`);
    cliCmd = psVars.length ? `${psVars.join("; ")}; irm ${base}/join.ps1 | iex` : `irm ${base}/join.ps1 | iex`;
    if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedWin"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToUnix"))}</button>`;
  } else {
    const shVars = [];
    if (lvl !== "balanced") shVars.push(`OAD_LEVEL=${lvl}`);
    if (cpuOnly) shVars.push(`OAD_NO_GPU=1`);
    else if (gpuOnly) shVars.push(`OAD_MODE=gpu`);
    if (handle) shVars.push(`OAD_NODE="${handle}"`);
    cliCmd = shVars.length ? `curl -sSL ${base}/join.sh | ${shVars.join(" ")} bash` : `curl -sSL ${base}/join.sh | bash`;
    if (osWrap) osWrap.innerHTML = `${escHtml(t("detectedUnix"))} · <button type="button" class="os-switch" onclick="toggleJoinOs()">${escHtml(t("switchToWin"))}</button>`;
  }
  const manualEl = document.getElementById("manualCliCmd");
  if (manualEl) manualEl.textContent = cliCmd;
}

function copyJoinCmd() {
  const txt = document.getElementById("joinCmd")?.textContent || "";
  const btn = document.getElementById("copyBtn");
  if (!txt || !navigator.clipboard?.writeText) return;
  navigator.clipboard.writeText(txt).then(() => {
    if (btn) { btn.textContent = t("copied"); setTimeout(() => { btn.textContent = t("copyBtn"); }, 1800); }
  }).catch(() => {});
}

function copyManualCli() {
  const txt = document.getElementById("manualCliCmd")?.textContent || "";
  const btn = document.getElementById("copyCliBtn");
  if (!txt || !navigator.clipboard?.writeText) return;
  navigator.clipboard.writeText(txt).then(() => {
    if (btn) { btn.textContent = t("copied"); setTimeout(() => { btn.textContent = t("copyBtn"); }, 1800); }
  }).catch(() => {});
}

function renderLivePanel(st) {
  const dot = document.getElementById("liveDot");
  const pillText = document.getElementById("livePillText");
  const tbody = document.getElementById("liveNodesBody");
  const summaryEl = document.getElementById("livePanelSummary");
  if (!dot || !pillText || !tbody || !summaryEl) return;
  const total = st.active_total || 0;
  const cores = st.total_cores || 0;
  const agents = st.active_agent || 0;
  const cpuNodes = st.active_cpu || 0;
  const gpuNodes = st.active_gpu || 0;
  if (total === 0) {
    dot.classList.add("idle");
    pillText.textContent = t("zeroActivePill");
    summaryEl.textContent = t("zeroActiveSub");
    tbody.innerHTML = `<tr><td colspan="6" style="color:var(--muted)">${escHtml(t("zeroActiveRow"))}</td></tr>`;
    return;
  }
  dot.classList.remove("idle");
  const fr = (activeLang === "fr");
  const parts = [];
  if (cpuNodes > 0) parts.push(fr ? `${cpuNodes} PC (${cores} cœurs)` : `${cpuNodes} PC (${cores} cores)`);
  if (gpuNodes > 0) parts.push(`${gpuNodes} GPU`);
  if (agents > 0) parts.push(fr ? `${agents} agent${agents > 1 ? 's' : ''} IA` : `${agents} AI agent${agents > 1 ? 's' : ''}`);
  if (!parts.length) parts.push(fr ? `${total} nœud(s) actif(s)` : `${total} active node(s)`);
  pillText.textContent = parts.join(" · ");
  summaryEl.textContent = fr
    ? `${cpuNodes} PC · ${gpuNodes} GPU · ${agents} Agent(s) IA · ${st.pending_submissions || 0} en attente`
    : `${cpuNodes} PC · ${gpuNodes} GPU · ${agents} AI Agent(s) · ${st.pending_submissions || 0} queued`;
  tbody.innerHTML = (st.nodes || []).map(n => {
    const mode = ["cpu", "agent", "gpu"].includes(n.mode) ? n.mode : "cpu";
    const machine = mode === "agent"
      ? [n.agent_tool || "AI Agent", n.model].filter(Boolean).join(" · ")
      : `${n.os || "-"} ${n.arch || ""} (${n.cores || 0} ${fr ? 'cœurs' : 'cores'})`.trim();
    const work = n.target_id || "-";
    return `<tr>
      <td>${formatContributorName(n.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(machine)}</td>
      <td><code>${escHtml(work)}</code></td>
      <td class="col-hide-md num">${(n.docked_count || 0).toLocaleString()}</td>
      <td style="color:var(--muted)">${formatAgo(n.last_seen_at)}</td>
    </tr>`;
  }).join("");
}

function renderLeaderboard() {
  const tbody = document.getElementById("leaderboardBody");
  const summaryEl = document.getElementById("lbSummary");
  if (!tbody) return;
  const items = mergeContributorsData(lastLeaderboard);
  if (items.length === 0) {
    if (summaryEl) summaryEl.textContent = "";
    tbody.innerHTML = `<tr><td colspan="7" style="color:var(--muted)">${escHtml(t("lbEmptyRow"))}</td></tr>`;
    return;
  }
  const deskDocked = lastLeaderboard ? (lastLeaderboard.total_docked_desk || 0) : 0;
  const deskGpu = lastLeaderboard ? (lastLeaderboard.total_gpu_md_desk || 0) : 0;
  const deskAudits = lastLeaderboard ? (lastLeaderboard.total_audits_desk || 0) : 0;
  const fr = (activeLang === "fr");
  if (summaryEl) {
    summaryEl.textContent = fr
      ? `${items.length} contributeur(s) · ${deskDocked.toLocaleString()} simulations · ${deskGpu} validations 37 °C · ${deskAudits} audits IA`
      : `${items.length} contributor(s) · ${deskDocked.toLocaleString()} simulations · ${deskGpu} 37 °C runs · ${deskAudits} AI audits`;
  }
  tbody.innerHTML = items.slice(0, 20).map((c, idx) => {
    const mode = ["cpu", "agent", "gpu"].includes(c.mode) ? c.mode : "cpu";
    const statusDot = `<span class="live-dot ${c.active ? '' : 'idle'}" style="display:inline-block;margin-right:7px"></span>`;
    const mach = [c.os || "-", c.cores ? `${c.cores} ${fr ? 'cœurs' : 'cores'}` : ""].filter(Boolean).join(" · ");
    const parts = [];
    if (c.docked_count > 0) parts.push(`${c.docked_count.toLocaleString()} sim`);
    const pTotal = Math.max(c.verified_subs || 0, c.pearls_desk || 0);
    if (pTotal > 0) parts.push(`${pTotal} ${fr ? 'perles' : 'hits'}`);
    if (c.gpu_md_count > 0) parts.push(`${c.gpu_md_count} GPU 37°C`);
    if (c.audits_count > 0) parts.push(`${c.audits_count} ${fr ? 'audits IA' : 'AI audits'}`);
    const contribStr = parts.length ? parts.join(" · ") : "0";
    return `<tr>
      <td class="num">${idx + 1}</td>
      <td>${statusDot}${formatContributorName(c.node_name)}</td>
      <td><span class="mode-badge mode-${mode}">${mode}</span></td>
      <td class="col-hide-md">${escHtml(mach)}</td>
      <td>${escHtml(contribStr)}</td>
      <td class="num"><strong>${(c.points || 0).toLocaleString()} pts</strong></td>
      <td class="col-hide-md" style="color:var(--muted)">${c.active ? t("onlineLabel") : formatAgo(c.last_seen_at)}</td>
    </tr>`;
  }).join("");
}

async function refreshLiveStatus() {
  const pillText = document.getElementById("livePillText");
  const dot = document.getElementById("liveDot");
  if (!OAD_DESK_URL || !OAD_DESK_KEY) {
    if (pillText) pillText.textContent = t("deskOffline");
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
      renderLeaderboard();
    }
    renderLivePanel(st);
  } catch (_err) {
    if (dot) dot.classList.add("idle");
    if (pillText) pillText.textContent = t("deskUnavail");
    renderLeaderboard();
  }
}

function onLangChanged() {
  renderJoinBox();
  renderLeaderboard();
  if (lastLiveStatus) renderLivePanel(lastLiveStatus);
}

function init() {
  applyStaticI18n();
  renderJoinBox();
  renderLeaderboard();
  refreshLiveStatus();
  setInterval(refreshLiveStatus, 30000);
}

window.addEventListener("DOMContentLoaded", init);
</script>
</body>
</html>"""


def _build_observatory_redirect_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Aging Targets — OpenAgingLab</title>
  <link rel="canonical" href="https://openaginglab.org/targets.html" />
  <meta http-equiv="refresh" content="0; url=targets.html" />
  <script>location.replace("targets.html" + (location.search || "") + (location.hash || ""));</script>
</head>
<body style="font-family:system-ui,sans-serif;padding:40px;color:#111827">
  <p>Redirecting to <a href="targets.html" style="color:#047857;font-weight:600">Aging Targets</a>…</p>
</body>
</html>"""


def _build_wetlab_redirect_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Candidates &amp; Labs — OpenAgingLab</title>
  <link rel="canonical" href="https://openaginglab.org/results.html" />
  <meta http-equiv="refresh" content="0; url=results.html#wetlab" />
  <script>location.replace("results.html" + (location.hash || "#wetlab"));</script>
</head>
<body style="font-family:system-ui,sans-serif;padding:40px;color:#111827">
  <p>Redirecting to <a href="results.html#wetlab" style="color:#047857;font-weight:600">Candidates &amp; Labs</a>…</p>
</body>
</html>"""


def write_all_pages(docs_dir: Path, desk_url: str, desk_key: str) -> None:
    """Render all 5 OpenAgingLab pages plus observatory.html & wetlab.html compatibility redirects."""
    docs_dir.mkdir(parents=True, exist_ok=True)
    _write_finalist_2d_svgs(docs_dir)
    pages = {
        "index.html": _build_index_html(),
        "targets.html": _build_targets_html(),
        "results.html": _build_results_html(),
        "observatory.html": _build_observatory_redirect_html(),
        "method.html": _build_method_html(),
        "join.html": _build_join_html(),
        "wetlab.html": _build_wetlab_redirect_html(),
    }
    for fname, raw_html in pages.items():
        rendered = (
            raw_html
            .replace("__OAD_DESK_URL__", json.dumps(desk_url))
            .replace("__OAD_DESK_KEY__", json.dumps(desk_key))
        )
        (docs_dir / fname).write_text(rendered, encoding="utf-8")

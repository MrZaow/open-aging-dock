"""Continuous 24/7 sharded 3D ensemble docking + active-learning worker."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import base64
import csv
import ctypes
import hashlib
import json
import shutil
import socket
import sqlite3
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))

from auto_update import has_remote_update, trigger_auto_update
from desk_client import (
    claim_shard,
    complete_shard,
    default_anonymous_node_name,
    fetch_dispatch_policy,
    fetch_pending_designs,
    report_target_progress,
    send_heartbeat,
    submit_candidate_to_desk,
)
from dock_core import ORGANIC_ELEMENTS, max_tanimoto_to_fps, prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock, standardize_and_profile
from prepare_library import build_next_chembl_shards
from verify_candidate import is_clinical_repurposing_phase, verify_candidate

TARGETS_DIR = ROOT_DIR / "targets"
SHARDS_DIR = ROOT_DIR / "data" / "shards"
RESULTS_DIR = ROOT_DIR / "results"
STATE_DIR = ROOT_DIR / "state"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
DOCS_POSES_DIR = ROOT_DIR / "docs" / "poses"
VINA_EXE = resolve_vina_exe(ROOT_DIR)
DB_PATH = RESULTS_DIR / "open_aging_dock.db"

_AL_FP_GEN = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=512)
_W_TARGET: dict = {}


def set_low_priority() -> None:
    """Set Windows process priority to BELOW_NORMAL so the PC remains responsive 24/7."""
    if os.name == "nt":
        BELOW_NORMAL_PRIORITY_CLASS = 0x00004000
        handle = ctypes.windll.kernel32.GetCurrentProcess()
        ctypes.windll.kernel32.SetPriorityClass(handle, BELOW_NORMAL_PRIORITY_CLASS)


def init_dock_worker() -> None:
    """Spawned worker initializer."""
    set_low_priority()


def smiles_to_fp512(smiles: str) -> np.ndarray | None:
    """Convert SMILES to 512-bit float32 Morgan fingerprint for active learning."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    arr = np.zeros(512, dtype=np.float32)
    fp = _AL_FP_GEN.GetFingerprintAsNumPy(mol)
    arr[:] = fp
    return arr


def dock_stage1_task(args: tuple) -> dict:
    """Stage 1 task: novelty check + single-conformation fast Vina docking."""
    mol_row, target_id, conf0, known_bitstrings, exhaustiveness = args
    smiles = mol_row["smiles"]
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return {"ok": False, "mol_row": mol_row, "error": "invalid_smiles"}

    elems = {a.GetSymbol() for a in mol.GetAtoms()}
    if not elems.issubset(ORGANIC_ELEMENTS):
        return {
            "ok": True,
            "mol_row": mol_row,
            "max_tanimoto": 0.0,
            "stage1_kcal": None,
            "status": "SKIPPED_UNSUPPORTED_ELEMENT",
        }

    known_fps = [DataStructs.CreateFromBitString(bs) for bs in known_bitstrings]
    max_tan = round(max_tanimoto_to_fps(mol, known_fps), 4)
    if max_tan >= 0.40:
        return {
            "ok": True,
            "mol_row": mol_row,
            "max_tanimoto": max_tan,
            "stage1_kcal": None,
            "status": "SKIPPED_KNOWN_ANALOG",
        }

    pdbqt_str, err = prepare_ligand_pdbqt(mol, seed=42)
    if not pdbqt_str:
        return {"ok": False, "mol_row": mol_row, "max_tanimoto": max_tan, "error": err}

    dk = run_vina_dock(
        VINA_EXE,
        ROOT_DIR / conf0["receptor_pdbqt"],
        pdbqt_str,
        conf0["box"],
        exhaustiveness=exhaustiveness,
        seed=42,
        cpu=1,
    )
    if not dk["ok"]:
        return {"ok": False, "mol_row": mol_row, "max_tanimoto": max_tan, "error": dk["error"]}

    return {
        "ok": True,
        "mol_row": mol_row,
        "max_tanimoto": max_tan,
        "stage1_kcal": dk["affinity_kcal"],
        "status": "STAGE1_DONE",
    }


def verify_stage2_task(args: tuple) -> dict:
    """Stage 2 task: high-precision ensemble verification across all conformations."""
    target_id, mol_row = args
    pose_out = DOCS_POSES_DIR / f"{target_id}_{mol_row['mol_id']}.pdbqt"
    res = verify_candidate(
        target_id=target_id,
        smiles=mol_row["smiles"],
        name=mol_row["name"],
        source_id=mol_row["mol_id"],
        exhaustiveness=12,
        save_pose=pose_out,
        timeout_s=300,
        clinical_phase=mol_row.get("clinical_phase", ""),
    )
    return {"mol_row": mol_row, "verify": res}


def init_db(conn: sqlite3.Connection) -> None:
    """Initialize WAL SQLite database for crash-safe 24/7 docking."""
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS worker_state (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS dock_results (
            target_id TEXT NOT NULL,
            mol_id TEXT NOT NULL,
            name TEXT NOT NULL,
            smiles TEXT NOT NULL,
            source TEXT NOT NULL,
            clinical_phase TEXT NOT NULL,
            shard TEXT NOT NULL,
            qed REAL NOT NULL,
            mw REAL NOT NULL,
            clogp REAL NOT NULL,
            max_tanimoto REAL NOT NULL,
            stage1_kcal REAL,
            stage2_conf1_kcal REAL,
            stage2_conf2_kcal REAL,
            consensus_kcal REAL,
            n_pocket_contacts INTEGER,
            n_polar_contacts INTEGER,
            contacted_residues TEXT,
            status TEXT NOT NULL,
            docked_at TEXT NOT NULL,
            PRIMARY KEY (target_id, mol_id)
        );

        CREATE TABLE IF NOT EXISTS pearls (
            pearl_id TEXT PRIMARY KEY,
            target_id TEXT NOT NULL,
            mol_id TEXT NOT NULL,
            name TEXT NOT NULL,
            smiles TEXT NOT NULL,
            source TEXT NOT NULL,
            clinical_phase TEXT NOT NULL,
            consensus_kcal REAL NOT NULL,
            conf1_kcal REAL NOT NULL,
            conf2_kcal REAL,
            max_tanimoto REAL NOT NULL,
            qed REAL NOT NULL,
            n_pocket_contacts INTEGER NOT NULL,
            n_polar_contacts INTEGER NOT NULL,
            contacted_residues TEXT NOT NULL,
            pose_path TEXT NOT NULL,
            audited INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_dock_stage1 ON dock_results(target_id, stage1_kcal ASC);
        CREATE INDEX IF NOT EXISTS idx_dock_cons ON dock_results(target_id, consensus_kcal ASC);
        CREATE INDEX IF NOT EXISTS idx_pearls_cons ON pearls(target_id, consensus_kcal ASC);
    """)
    conn.commit()


def load_shard(shard_path: Path, clinical_only: bool = False) -> list[dict]:
    """Read a molecule shard TSV, optionally filtering strictly to human clinical phases."""
    rows = []
    with shard_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            phase = row["clinical_phase"]
            if clinical_only and not is_clinical_repurposing_phase(phase):
                continue
            rows.append({
                "mol_id": row["mol_id"],
                "name": row["name"],
                "smiles": row["smiles"],
                "source": row["source"],
                "clinical_phase": phase,
                "moa": row.get("moa", ""),
                "mw": float(row["mw"]),
                "clogp": float(row["clogp"]),
                "qed": float(row["qed"]),
                "shard": shard_path.name,
            })
    return rows


def select_active_learning_batch(
    conn: sqlite3.Connection,
    target_id: str,
    undocked: list[dict],
    batch_size: int,
    rng: np.random.Generator,
) -> list[dict]:
    """Use fast pure-NumPy Ridge Regression on 512-bit Morgan FPs to prioritize hits."""
    if len(undocked) <= batch_size:
        return undocked

    train_rows = conn.execute(
        """SELECT smiles, stage1_kcal FROM dock_results
           WHERE target_id=? AND stage1_kcal IS NOT NULL
           ORDER BY docked_at DESC LIMIT 3000""",
        (target_id,),
    ).fetchall()

    if len(train_rows) < 120:
        idx = rng.choice(len(undocked), size=batch_size, replace=False)
        return [undocked[int(i)] for i in idx]

    x_list = []
    y_list = []
    for smi, kcal in train_rows:
        fp = smiles_to_fp512(smi)
        if fp is not None:
            x_list.append(fp)
            y_list.append(float(kcal))

    if len(x_list) < 100:
        idx = rng.choice(len(undocked), size=batch_size, replace=False)
        return [undocked[int(i)] for i in idx]

    X_tr = np.vstack(x_list)
    y_tr = np.array(y_list, dtype=np.float32)
    y_mean = float(y_tr.mean())
    y_c = y_tr - y_mean

    # Pure-NumPy Ridge regression (alpha = 25.0) -> immune to OpenMP deadlocks
    reg = 25.0 * np.eye(512, dtype=np.float32)
    w = np.linalg.solve(X_tr.T @ X_tr + reg, X_tr.T @ y_c)

    # Predict on up to 2,500 random candidates from undocked pool (fast & bounded)
    pool_size = min(len(undocked), 2500)
    cand_idx = rng.choice(len(undocked), size=pool_size, replace=False)
    cand_fps = []
    cand_valid_pos = []
    for pos in cand_idx:
        fp = smiles_to_fp512(undocked[int(pos)]["smiles"])
        if fp is not None:
            cand_fps.append(fp)
            cand_valid_pos.append(int(pos))

    if not cand_fps:
        idx = rng.choice(len(undocked), size=batch_size, replace=False)
        return [undocked[int(i)] for i in idx]

    X_cand = np.vstack(cand_fps)
    preds = X_cand @ w + y_mean  # lower kcal/mol = stronger predicted binding

    n_exploit = int(round(batch_size * 0.85))
    n_explore = batch_size - n_exploit
    best_local = np.argsort(preds)[:n_exploit]
    chosen_pos = [cand_valid_pos[int(i)] for i in best_local]
    chosen_set = set(chosen_pos)

    remaining_pos = [p for p in cand_valid_pos if p not in chosen_set]
    if remaining_pos and n_explore > 0:
        exp_pick = rng.choice(remaining_pos, size=min(n_explore, len(remaining_pos)), replace=False)
        chosen_pos.extend(int(x) for x in exp_pick)

    return [undocked[p] for p in chosen_pos]


def export_daily_pearl_brief(conn: sqlite3.Connection) -> Path:
    """Export compact (<6 KB) brief of newly found pearls / top hits for the 3:00 AM AI audit."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    pearls = conn.execute(
        """SELECT pearl_id, target_id, mol_id, name, smiles, source, clinical_phase,
                  consensus_kcal, conf1_kcal, conf2_kcal, max_tanimoto, qed,
                  n_pocket_contacts, n_polar_contacts, contacted_residues
           FROM pearls
           WHERE audited = 0
           ORDER BY consensus_kcal ASC
           LIMIT 5"""
    ).fetchall()

    # Fallback: include top un-audited Stage-2 strong hits if fewer than 3 pearls exist yet
    strong_hits = []
    if len(pearls) < 3:
        strong_hits = conn.execute(
            """SELECT target_id, mol_id, name, smiles, source, clinical_phase,
                      consensus_kcal, stage2_conf1_kcal, stage2_conf2_kcal,
                      max_tanimoto, qed, n_pocket_contacts, n_polar_contacts, contacted_residues
               FROM dock_results
               WHERE status IN ('PASS_PEARL', 'PASS_STRONG_HIT')
               ORDER BY consensus_kcal ASC
               LIMIT 5"""
        ).fetchall()

    counts = conn.execute(
        "SELECT target_id, COUNT(*), MIN(stage1_kcal) FROM dock_results GROUP BY target_id"
    ).fetchall()
    brief = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "progress_by_target": {
            r[0]: {"docked": int(r[1]), "best_stage1_kcal": r[2]} for r in counts
        },
        "unaudited_pearls": [
            {
                "pearl_id": r[0],
                "target_id": r[1],
                "mol_id": r[2],
                "name": r[3],
                "smiles": r[4],
                "source": r[5],
                "clinical_phase": r[6],
                "consensus_kcal": r[7],
                "conf1_kcal": r[8],
                "conf2_kcal": r[9],
                "max_tanimoto": r[10],
                "qed": r[11],
                "n_pocket_contacts": r[12],
                "n_polar_contacts": r[13],
                "contacted_residues": r[14],
            }
            for r in pearls
        ],
        "top_strong_hits": [
            {
                "target_id": r[0],
                "mol_id": r[1],
                "name": r[2],
                "smiles": r[3],
                "source": r[4],
                "clinical_phase": r[5],
                "consensus_kcal": r[6],
                "conf1_kcal": r[7],
                "conf2_kcal": r[8],
                "max_tanimoto": r[9],
                "qed": r[10],
                "n_pocket_contacts": r[11],
                "n_polar_contacts": r[12],
                "contacted_residues": r[13],
            }
            for r in strong_hits
        ],
    }
    brief_path = RESULTS_DIR / "daily_pearl_brief.json"
    brief_path.write_text(json.dumps(brief, indent=2), encoding="utf-8")
    return brief_path


def export_submission(
    target_id: str,
    mol_row: dict,
    vr: dict,
    pose_path: Path,
    node_name: str,
) -> Path:
    """Write a portable JSON submission for multi-machine GitHub PR verification."""
    SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)
    sub_id = f"{target_id}_{mol_row['mol_id']}"
    confs_out = vr.get("conformations", [])
    payload = {
        "submission_id": sub_id,
        "target_id": target_id,
        "mol_id": mol_row["mol_id"],
        "name": mol_row["name"],
        "smiles": mol_row["smiles"],
        "source": mol_row["source"],
        "clinical_phase": mol_row["clinical_phase"],
        "node_name": node_name,
        "verdict": vr["verdict"],
        "consensus_kcal": vr.get("consensus_kcal"),
        "conf1_kcal": confs_out[0]["affinity_kcal"] if len(confs_out) >= 1 else None,
        "conf2_kcal": confs_out[1]["affinity_kcal"] if len(confs_out) >= 2 else None,
        "max_tanimoto": vr.get("max_tanimoto"),
        "qed": mol_row["qed"],
        "n_pocket_contacts": vr.get("min_pocket_contacts"),
        "n_polar_contacts": vr.get("min_polar_contacts"),
        "contacted_residues": ", ".join((vr.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10]),
        "pose_pdbqt": pose_path.read_text(encoding="utf-8", errors="replace").replace("\x00", "") if pose_path.exists() else "",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    if vr.get("known_primary_target") is not None:
        payload["known_primary_target"] = vr["known_primary_target"]
    out_path = SUBMISSIONS_DIR / f"{sub_id}.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out_path


def _has_real_git() -> bool:
    """Return True only if inside a .git clone with a working git binary (no macOS CLT stub popup)."""
    if not (ROOT_DIR / ".git").exists() or not shutil.which("git"):
        return False
    if sys.platform == "darwin":
        return subprocess.run(["xcode-select", "-p"], capture_output=True).returncode == 0
    return True


def _ensure_pr_open(repo: str, safe_node: str, branch: str, cwd: Path | None = None) -> None:
    """Create a PR with explicit title/body if no open PR already exists for `branch`."""
    pr_cnt = subprocess.run(
        ["gh", "pr", "list", "-R", repo, "--head", branch, "--state", "open", "--json", "number", "--jq", "length"],
        cwd=cwd, capture_output=True, text=True,
    )
    if pr_cnt.returncode == 0 and pr_cnt.stdout.strip() not in ("", "0"):
        return
    subprocess.run(
        [
            "gh", "pr", "create", "-R", repo, "--base", "main", "--head", branch,
            "--title", f"Add verified 3D docking submissions from {safe_node}",
            "--body", f"Automated batch of PASS_PEARL 3D docking submissions from `{safe_node}` (verified via AutoDock Vina 1.2.7).",
        ],
        cwd=cwd, capture_output=True, text=True, check=True,
    )


def _submit_via_gh_api(sub_paths: list[Path], safe_node: str, branch: str) -> None:
    """Upload a batch of submissions in one commit via GitHub Git Data API (works without .git/Xcode CLT)."""
    repo = "MrZaow/open-aging-dock"
    auth = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
    if auth.returncode != 0:
        print(f"[auto-submit] Saved {len(sub_paths)} file(s) locally in submissions/ (run 'gh auth login' for auto-PR)")
        return

    ref_check = subprocess.run(
        ["gh", "api", f"repos/{repo}/git/ref/heads/{branch}", "--jq", ".object.sha"],
        capture_output=True, text=True,
    )
    if ref_check.returncode == 0 and ref_check.stdout.strip():
        head_sha = ref_check.stdout.strip()
    else:
        head_sha = subprocess.run(
            ["gh", "api", f"repos/{repo}/git/ref/heads/main", "--jq", ".object.sha"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        subprocess.run(
            ["gh", "api", "-X", "POST", f"repos/{repo}/git/refs", "-f", f"ref=refs/heads/{branch}", "-f", f"sha={head_sha}"],
            capture_output=True, text=True, check=True,
        )

    base_tree_sha = subprocess.run(
        ["gh", "api", f"repos/{repo}/git/commits/{head_sha}", "--jq", ".tree.sha"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()

    tree_entries = []
    for sp in sub_paths:
        blob_sha = subprocess.run(
            ["gh", "api", "-X", "POST", f"repos/{repo}/git/blobs", "--input", "-"],
            input=json.dumps({"content": base64.b64encode(sp.read_bytes()).decode("ascii"), "encoding": "base64"}),
            capture_output=True, text=True, check=True,
        )
        bsha = json.loads(blob_sha.stdout)["sha"]
        tree_entries.append({"path": f"submissions/{sp.name}", "mode": "100644", "type": "blob", "sha": bsha})

    tree_resp = subprocess.run(
        ["gh", "api", "-X", "POST", f"repos/{repo}/git/trees", "--input", "-"],
        input=json.dumps({"base_tree": base_tree_sha, "tree": tree_entries}),
        capture_output=True, text=True, check=True,
    )
    new_tree_sha = json.loads(tree_resp.stdout)["sha"]

    commit_resp = subprocess.run(
        ["gh", "api", "-X", "POST", f"repos/{repo}/git/commits", "--input", "-"],
        input=json.dumps({
            "message": f"Add {len(sub_paths)} verified 3D candidate(s) from {safe_node}",
            "tree": new_tree_sha,
            "parents": [head_sha],
        }),
        capture_output=True, text=True, check=True,
    )
    new_commit_sha = json.loads(commit_resp.stdout)["sha"]

    subprocess.run(
        ["gh", "api", "-X", "PATCH", f"repos/{repo}/git/refs/heads/{branch}", "-f", f"sha={new_commit_sha}"],
        capture_output=True, text=True, check=True,
    )
    _ensure_pr_open(repo, safe_node, branch)
    print(f"[auto-submit] Batch uploaded {len(sub_paths)} file(s) via gh API on branch {branch}")


def _has_remote_update() -> bool:
    """Return True if origin/main has new commits compared to local HEAD (git or tarball)."""
    return has_remote_update(ROOT_DIR, STATE_DIR)


def auto_submit_to_github(sub_paths: list[Path], node_name: str) -> None:
    """Commit/upload verified candidate batch to a contributor branch + optional PR (non-fatal)."""
    if not sub_paths:
        return
    safe_node = "".join(c if c.isalnum() or c in "-_" else "-" for c in node_name).strip("-") or "node"
    branch = f"node/{safe_node}"
    try:
        # Prefer gh API first so local checkout stays clean on 'main' for --auto-update
        if shutil.which("gh"):
            auth = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
            if auth.returncode == 0:
                _submit_via_gh_api(sub_paths, safe_node, branch)
                return

        if not _has_real_git():
            print(f"[auto-submit] Saved {len(sub_paths)} file(s) locally in submissions/ (no .git/gh configured)")
            return

        cur = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=ROOT_DIR, capture_output=True, text=True, check=True,
        ).stdout.strip()
        if cur != branch:
            subprocess.run(["git", "checkout", "-B", branch], cwd=ROOT_DIR, check=True, capture_output=True, text=True)
        subprocess.run(["git", "add", *[str(p) for p in sub_paths]], cwd=ROOT_DIR, check=True, capture_output=True, text=True)
        diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT_DIR)
        if diff.returncode != 0:
            subprocess.run(
                ["git", "commit", "-m", f"Add {len(sub_paths)} verified 3D candidate(s) from {safe_node}"],
                cwd=ROOT_DIR, check=True, capture_output=True, text=True,
            )
            subprocess.run(["git", "push", "-u", "origin", branch], cwd=ROOT_DIR, check=True, capture_output=True, text=True)
            if shutil.which("gh"):
                _ensure_pr_open("MrZaow/open-aging-dock", safe_node, branch, cwd=ROOT_DIR)
            print(f"[auto-submit] Pushed {len(sub_paths)} file(s) on branch {branch}")
    except Exception as exc:
        print(f"[auto-submit] Non-fatal submission skipped ({exc})")


def _resolve_dynamic_targets(
    local_target_ids: list[str],
    cli_targets: str,
    no_desk: bool,
    node_name: str,
) -> tuple[list[str], int, bool]:
    """Resolve active target priority order from Desk policy, or fallback cleanly."""
    if cli_targets != "all" or no_desk:
        return list(local_target_ids), 60, False
    pol = fetch_dispatch_policy(mode="cpu", node_name=node_name)
    if isinstance(pol, dict) and "cpu_targets" in pol:
        raw_targets = [str(t) for t in (pol.get("cpu_targets") or []) if str(t) in local_target_ids]
        sleep_s = max(30, min(900, int(pol.get("idle_sleep_seconds") or 300)))
        return raw_targets, sleep_s, True
    return list(local_target_ids), 60, False


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAgingDock 24/7 sharded 3D docking worker.")
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    parser.add_argument("--low-priority", action="store_true", default=True)
    parser.add_argument("--targets", default="all", help="Comma-separated target IDs or 'all'")
    parser.add_argument("--shards", default="all", help="'all', 'even', 'odd', or comma-separated shard names/stems")
    parser.add_argument("--node-name", default="", help="Optional contributor alias (defaults to anonymous node-<hex>)")
    parser.add_argument("--auto-submit", action="store_true", help="Auto commit/push verified submissions to GitHub.")
    parser.add_argument(
        "--gh-submit-interval",
        type=float,
        default=float(os.environ.get("OAD_GH_SUBMIT_INTERVAL", "900")),
        help="Minimum seconds between GitHub PR pushes (Desk uploads stay immediate).",
    )
    parser.add_argument("--auto-update", action="store_true", help="Exit code 42 when origin/main has new commits.")
    parser.add_argument("--no-desk", action="store_true", help="Disable Supabase Desk live telemetry & shard leases.")
    parser.add_argument("--no-auto-expand", action="store_true", help="Stop when local shards finish instead of downloading next ChEMBL shards.")
    parser.add_argument("--include-catalog", action="store_true", help="Also screen non-clinical ChEMBL catalog shards after clinical shards (or set OAD_INCLUDE_CATALOG=1).")
    parser.add_argument("--clinical-first", dest="clinical_first", action="store_true", default=True, help="Prioritize Launched/Phase 3/Phase 2 clinical molecules before other rows (default: True).")
    parser.add_argument("--no-clinical-first", dest="clinical_first", action="store_false", help="Disable clinical phase prioritization inside shards.")
    parser.add_argument("--stage1-margin", type=float, default=0.6, help="Margin above pearl_affinity_cutoff (kcal/mol) to queue Stage-2 verification (default: 0.6).")
    parser.add_argument("--batch-size", type=int, default=0, help="Override batch size per target cycle (default: 50, or 10 in smoke test).")
    parser.add_argument("--smoke-test", action="store_true", help="Fast bounded verification run.")
    parser.add_argument("--max-minutes", type=float, default=0.0)
    args = parser.parse_args()
    args.auto_update = bool(args.auto_update or os.environ.get("OAD_AUTO_UPDATE", "").strip() == "1")
    args.include_catalog = bool(args.include_catalog or os.environ.get("OAD_INCLUDE_CATALOG", "").strip() == "1")
    args.node_name = (args.node_name or os.environ.get("OAD_NODE", "")).strip() or default_anonymous_node_name(STATE_DIR, mode="cpu")

    if args.low_priority:
        set_low_priority()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_POSES_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    # Load benchmark-validated targets
    targets_meta: dict[str, dict] = {}
    known_bitstrings_by_target: dict[str, list[str]] = {}
    for t_dir in sorted(TARGETS_DIR.iterdir()):
        t_json = t_dir / "target.json"
        if not t_json.exists():
            continue
        meta = json.loads(t_json.read_text(encoding="utf-8"))
        if args.targets != "all" and meta["target_id"] not in args.targets.split(","):
            continue
        if not meta.get("benchmark_passed", False):
            print(f"[skip] Target {meta['target_id']} has not passed blind benchmark.")
            continue
        targets_meta[meta["target_id"]] = meta
        actives = json.loads((t_dir / "known_actives.json").read_text(encoding="utf-8"))
        known_bitstrings_by_target[meta["target_id"]] = [a["fp_bitstring"] for a in actives if a.get("fp_bitstring")]

    if not targets_meta:
        raise RuntimeError("No benchmark-passed targets available.")

    all_shards = sorted(SHARDS_DIR.glob("shard_*.tsv"))
    clinical_priority = {
        "shard_000_otc_nutra.tsv": 0,
        "shard_000_otc_community.tsv": 1,
        "shard_000_approved.tsv": 2,
        "shard_000_clinical_p4.tsv": 3,
        "shard_000_clinical_p123.tsv": 4,
    }
    clinical_shards = sorted(
        [s for s in all_shards if s.name.startswith("shard_000_")],
        key=lambda s: (clinical_priority.get(s.name, 9), s.name),
    )
    catalog_shards = [s for s in all_shards if not s.name.startswith("shard_000_")]
    node_seed = int.from_bytes(hashlib.sha256(args.node_name.encode("utf-8")).digest()[:4], "little")
    if args.shards == "even":
        shards = [s for i, s in enumerate(all_shards) if i % 2 == 0]
    elif args.shards == "odd":
        shards = [s for i, s in enumerate(all_shards) if i % 2 == 1]
    elif args.shards == "auto":
        if not args.include_catalog and clinical_shards:
            shards = list(clinical_shards)
        else:
            perm = np.random.default_rng(node_seed).permutation(len(catalog_shards)) if catalog_shards else []
            shards = list(clinical_shards) + [catalog_shards[int(i)] for i in perm]
    elif args.shards == "all":
        shards = list(clinical_shards) + (list(catalog_shards) if args.include_catalog else [])
    else:
        wanted = {x.strip() for x in args.shards.split(",") if x.strip()}
        shards = [s for s in all_shards if s.name in wanted or s.stem in wanted]
    if not shards:
        raise RuntimeError(f"No molecule shards matched --shards={args.shards!r} in data/shards/.")

    target_ids = sorted(targets_meta.keys())
    if len(target_ids) > 1:
        rot = node_seed % len(target_ids)
        target_ids = target_ids[rot:] + target_ids[:rot]
    initial_targets, _, initial_from_policy = _resolve_dynamic_targets(
        target_ids, args.targets, args.no_desk, args.node_name
    )
    t0 = time.time()
    max_seconds = 60.0 if args.smoke_test else (args.max_minutes * 60.0 if args.max_minutes > 0 else float("inf"))
    batch_size = 10 if args.smoke_test else (args.batch_size if args.batch_size > 0 else 50)
    stage1_exh = 4
    rng = np.random.default_rng(node_seed if args.shards == "auto" else 42)

    print(
        f"[worker] Starting node={args.node_name} with {args.workers} workers | "
        f"repurposing_only={not args.include_catalog} | "
        f"targets={initial_targets if initial_from_policy else target_ids} "
        f"(policy={'desk' if initial_from_policy else 'local'}) | "
        f"shards={len(shards)} ({args.shards}: {[s.name for s in shards]}) | smoke_test={args.smoke_test}"
    )

    total_docked_all = conn.execute("SELECT COUNT(*) FROM dock_results").fetchone()[0]
    total_pearls_all = conn.execute("SELECT COUNT(*) FROM pearls").fetchone()[0]
    hb_state = {
        "target_id": (initial_targets[0] if initial_targets else target_ids[0]),
        "shard": (shards[0].name if initial_targets else "idle:all-targets-paused"),
        "docked_count": total_docked_all,
        "pearls_count": total_pearls_all,
    }
    hb_stop = threading.Event()
    if not args.no_desk:
        hb = send_heartbeat(
            node_name=args.node_name,
            mode="cpu",
            cores=args.workers,
            target_id=hb_state["target_id"],
            shard=hb_state["shard"],
            docked_count=hb_state["docked_count"],
            pearls_count=hb_state["pearls_count"],
            state_dir=STATE_DIR,
        )
        if hb and hb.get("ok"):
            print(f"[desk] Live heartbeat OK | actifs={hb.get('active_total')} | coeurs={hb.get('total_cores')}")

        def _heartbeat_loop() -> None:
            while not hb_stop.wait(90.0):
                try:
                    snap = dict(hb_state)
                    send_heartbeat(
                        node_name=args.node_name,
                        mode="cpu",
                        cores=args.workers,
                        target_id=snap["target_id"],
                        shard=snap["shard"],
                        docked_count=snap["docked_count"],
                        pearls_count=snap["pearls_count"],
                        state_dir=STATE_DIR,
                    )
                except Exception:
                    pass

        threading.Thread(target=_heartbeat_loop, daemon=True).start()

    from build_site import build_site

    shard_by_name = {s.name: s for s in shards}
    last_beat_ts = time.time()
    pending_gh_submissions: dict[str, Path] = {}
    last_gh_submit_ts = time.time()

    def flush_gh_submissions(force: bool = False) -> None:
        nonlocal last_gh_submit_ts
        if not args.auto_submit or not pending_gh_submissions:
            return
        due = (
            force
            or args.smoke_test
            or len(pending_gh_submissions) >= 25
            or (time.time() - last_gh_submit_ts >= args.gh_submit_interval)
        )
        if not due:
            return
        auto_submit_to_github(list(pending_gh_submissions.values()), args.node_name)
        pending_gh_submissions.clear()
        last_gh_submit_ts = time.time()

    with ProcessPoolExecutor(max_workers=args.workers, initializer=init_dock_worker) as executor:
        shard_cursor = {tid: 0 for tid in target_ids}
        batches_done = 0

        def _process_pending_ai_designs() -> int:
            if args.no_desk or args.smoke_test or not args.include_catalog:
                return 0
            designs = fetch_pending_designs(limit=8)
            if not designs:
                return 0
            processed = 0
            for d in designs:
                tid = str(d.get("target_id") or "").strip()
                did = str(d.get("design_id") or "").strip()
                smi = str(d.get("smiles") or "").strip()
                if not tid or not did or not smi or tid not in targets_meta:
                    continue
                exists = conn.execute(
                    "SELECT 1 FROM dock_results WHERE target_id=? AND mol_id=?",
                    (tid, did),
                ).fetchone()
                if exists:
                    continue
                _, prof = standardize_and_profile(smi, skip_heavy_checks=True)
                src_label = f"AI-Design · {d.get('node_name') or 'agent'}"[:48]
                m_row = {
                    "mol_id": did,
                    "name": str(d.get("name") or did)[:80],
                    "smiles": smi,
                    "source": src_label,
                    "clinical_phase": "AI Design",
                    "mw": float(prof["mw"]) if prof else 0.0,
                    "clogp": float(prof["clogp"]) if prof else 0.0,
                    "qed": float(prof["qed"]) if prof else 0.0,
                }
                try:
                    s2 = verify_stage2_task((tid, m_row))
                except Exception:
                    continue
                vr = s2["verify"]
                confs_out = vr.get("conformations", [])
                c1 = confs_out[0]["affinity_kcal"] if len(confs_out) >= 1 else None
                c2 = confs_out[1]["affinity_kcal"] if len(confs_out) >= 2 else None
                cons = vr.get("consensus_kcal")
                n_pc = vr.get("min_pocket_contacts")
                n_pol = vr.get("min_polar_contacts")
                res_str = ", ".join((vr.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10])
                now_iso = datetime.now(timezone.utc).isoformat()
                conn.execute(
                    """INSERT OR REPLACE INTO dock_results(
                        target_id, mol_id, name, smiles, source, clinical_phase, shard,
                        qed, mw, clogp, max_tanimoto, stage1_kcal, stage2_conf1_kcal, stage2_conf2_kcal,
                        consensus_kcal, n_pocket_contacts, n_polar_contacts, contacted_residues, status, docked_at
                    ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        tid, did, m_row["name"], smi, src_label, "AI Design", "ai-designs",
                        m_row["qed"], m_row["mw"], m_row["clogp"], vr.get("max_tanimoto", 0.0),
                        cons, c1, c2, cons, n_pc, n_pol, res_str, vr["verdict"], now_iso,
                    ),
                )
                if vr.get("verdict") == "PASS_PEARL":
                    pearl_id = f"{tid}_{did}"
                    pose_rel = f"poses/{pearl_id}.pdbqt"
                    conn.execute(
                        """INSERT OR IGNORE INTO pearls(
                            pearl_id, target_id, mol_id, name, smiles, source, clinical_phase,
                            consensus_kcal, conf1_kcal, conf2_kcal, max_tanimoto, qed,
                            n_pocket_contacts, n_polar_contacts, contacted_residues, pose_path, created_at
                        ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            pearl_id, tid, did, m_row["name"], smi, src_label, "AI Design",
                            cons, c1, c2, vr["max_tanimoto"], m_row["qed"],
                            n_pc, n_pol, res_str, pose_rel, now_iso,
                        ),
                    )
                    sub_path = export_submission(tid, m_row, vr, ROOT_DIR / "docs" / pose_rel, args.node_name)
                    try:
                        sub_payload = json.loads(sub_path.read_text(encoding="utf-8"))
                        submit_candidate_to_desk(sub_payload, state_dir=STATE_DIR)
                    except Exception:
                        pass
                    print(f"[ai-design] {pearl_id} -> PASS_PEARL ({cons} kcal/mol) uploaded to Desk")
                else:
                    print(f"[ai-design] {tid}_{did} -> {vr.get('verdict')}")
                conn.commit()
                processed += 1
            return processed

        last_dispatched_tid: str | None = None
        while time.time() - t0 < max_seconds:
            if _process_pending_ai_designs() > 0:
                export_daily_pearl_brief(conn)
                build_site(conn)
            active_targets, idle_sleep_s, from_policy = _resolve_dynamic_targets(
                target_ids, args.targets, args.no_desk, args.node_name
            )
            if from_policy and not active_targets:
                hb_state["shard"] = "idle:all-targets-paused"
                print(f"[dispatch] All targets paused/capped by Desk policy — sleeping {idle_sleep_s}s (0% CPU)...")
                if time.time() - last_beat_ts >= 30.0:
                    send_heartbeat(
                        node_name=args.node_name,
                        mode="cpu",
                        cores=args.workers,
                        target_id=hb_state["target_id"],
                        shard=hb_state["shard"],
                        docked_count=hb_state["docked_count"],
                        pearls_count=hb_state["pearls_count"],
                        state_dir=STATE_DIR,
                    )
                    last_beat_ts = time.time()
                sleep_left = min(float(idle_sleep_s), max(0.0, max_seconds - (time.time() - t0)))
                while sleep_left > 0 and time.time() - t0 < max_seconds:
                    time.sleep(min(5.0, sleep_left))
                    sleep_left -= 5.0
                if args.smoke_test:
                    break
                if args.auto_update and _has_remote_update():
                    flush_gh_submissions(force=True)
                    hb_stop.set()
                    conn.close()
                    trigger_auto_update(ROOT_DIR, reason="idle-wake")
                continue
            progressed_any = False
            for tid in active_targets:
                if time.time() - t0 >= max_seconds:
                    break
                meta = targets_meta[tid]
                conf0 = meta["conformations"][0]
                cutoff = float(meta["pearl_affinity_cutoff"])
                stage1_thresh = cutoff + float(args.stage1_margin)

                # Find first shard with undocked molecules for `tid` (prefer Desk shard lease in auto mode)
                undocked: list[dict] = []
                cur_shard_name = ""
                if args.shards == "auto" and not args.no_desk:
                    candidate_names = [s.name for s in shards[shard_cursor[tid]:]]
                    claimed_name = claim_shard(tid, candidate_names, args.node_name, state_dir=STATE_DIR)
                    if claimed_name and claimed_name in shard_by_name:
                        sp_claimed = shard_by_name[claimed_name]
                        rows_claimed = load_shard(sp_claimed, clinical_only=(not args.include_catalog))
                        done_claimed = {
                            r[0]
                            for r in conn.execute(
                                "SELECT mol_id FROM dock_results WHERE target_id=? AND shard=?",
                                (tid, sp_claimed.name),
                            ).fetchall()
                        }
                        undocked = [r for r in rows_claimed if r["mol_id"] not in done_claimed]
                        if undocked:
                            cur_shard_name = sp_claimed.name
                        else:
                            complete_shard(tid, sp_claimed.name, len(done_claimed), state_dir=STATE_DIR)

                while not undocked and shard_cursor[tid] < len(shards):
                    sp = shards[shard_cursor[tid]]
                    rows = load_shard(sp, clinical_only=(not args.include_catalog))
                    done_ids = {
                        r[0]
                        for r in conn.execute(
                            "SELECT mol_id FROM dock_results WHERE target_id=? AND shard=?",
                            (tid, sp.name),
                        ).fetchall()
                    }
                    undocked = [r for r in rows if r["mol_id"] not in done_ids]
                    if undocked:
                        cur_shard_name = sp.name
                        break
                    if not args.no_desk:
                        complete_shard(tid, sp.name, len(done_ids), state_dir=STATE_DIR)
                    shard_cursor[tid] += 1

                if not undocked:
                    continue

                if tid != last_dispatched_tid:
                    print(f"[dispatch] Active focus -> {tid} (order={active_targets})")
                    last_dispatched_tid = tid
                hb_state["target_id"] = tid
                hb_state["shard"] = cur_shard_name
                progressed_any = True
                pool = undocked
                if args.clinical_first:
                    for tier in ("otc/nutra", "launched", "phase 3", "phase 2/phase 3", "phase 2", "phase 1/phase 2", "phase 1"):
                        tier_rows = [
                            r for r in undocked
                            if str(r.get("clinical_phase", "")).strip().lower() == tier
                        ]
                        if tier_rows:
                            pool = tier_rows
                            break
                batch = select_active_learning_batch(conn, tid, pool, batch_size, rng)
                tasks = [(m, tid, conf0, known_bitstrings_by_target[tid], stage1_exh) for m in batch]

                stage2_queue: list[tuple[float, dict]] = []
                now_iso = datetime.now(timezone.utc).isoformat()
                for fut in as_completed([executor.submit(dock_stage1_task, t) for t in tasks]):
                    res = fut.result()
                    m = res["mol_row"]
                    if not res["ok"]:
                        conn.execute(
                            """INSERT OR REPLACE INTO dock_results(
                                target_id, mol_id, name, smiles, source, clinical_phase, shard,
                                qed, mw, clogp, max_tanimoto, status, docked_at
                            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                            (
                                tid, m["mol_id"], m["name"], m["smiles"], m["source"], m["clinical_phase"],
                                cur_shard_name, m["qed"], m["mw"], m["clogp"],
                                res.get("max_tanimoto", 0.0), f"ERR:{str(res.get('error',''))[:60]}", now_iso,
                            ),
                        )
                        continue

                    s1_kcal = res["stage1_kcal"]
                    conn.execute(
                        """INSERT OR REPLACE INTO dock_results(
                            target_id, mol_id, name, smiles, source, clinical_phase, shard,
                            qed, mw, clogp, max_tanimoto, stage1_kcal, status, docked_at
                        ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            tid, m["mol_id"], m["name"], m["smiles"], m["source"], m["clinical_phase"],
                            cur_shard_name, m["qed"], m["mw"], m["clogp"],
                            res["max_tanimoto"], s1_kcal, res["status"], now_iso,
                        ),
                    )
                    if s1_kcal is not None and s1_kcal <= stage1_thresh and res["max_tanimoto"] < 0.40:
                        stage2_queue.append((float(s1_kcal), m))

                conn.commit()
                stage2_queue.sort(key=lambda item: item[0])
                n_s2 = 0
                n_pearls = 0
                desk_ok = 0
                batch_submissions: list[Path] = []
                if stage2_queue:
                    s2_futs = [executor.submit(verify_stage2_task, (tid, m)) for _, m in stage2_queue]
                    for fut in as_completed(s2_futs):
                        s2 = fut.result()
                        m = s2["mol_row"]
                        vr = s2["verify"]
                        n_s2 += 1
                        confs_out = vr.get("conformations", [])
                        c1 = confs_out[0]["affinity_kcal"] if len(confs_out) >= 1 else None
                        c2 = confs_out[1]["affinity_kcal"] if len(confs_out) >= 2 else None
                        cons = vr.get("consensus_kcal")
                        n_pc = vr.get("min_pocket_contacts")
                        n_pol = vr.get("min_polar_contacts")
                        res_str = ", ".join((vr.get("best_pose_contacts") or {}).get("contacted_residues", [])[:10])
                        conn.execute(
                            """UPDATE dock_results
                               SET stage2_conf1_kcal=?, stage2_conf2_kcal=?, consensus_kcal=?,
                                   n_pocket_contacts=?, n_polar_contacts=?, contacted_residues=?,
                                   status=?
                               WHERE target_id=? AND mol_id=?""",
                            (c1, c2, cons, n_pc, n_pol, res_str, vr["verdict"], tid, m["mol_id"]),
                        )

                        if vr["verdict"] == "PASS_PEARL":
                            pearl_id = f"{tid}_{m['mol_id']}"
                            pose_rel = f"poses/{pearl_id}.pdbqt"
                            conn.execute(
                                """INSERT OR IGNORE INTO pearls(
                                    pearl_id, target_id, mol_id, name, smiles, source, clinical_phase,
                                    consensus_kcal, conf1_kcal, conf2_kcal, max_tanimoto, qed,
                                    n_pocket_contacts, n_polar_contacts, contacted_residues, pose_path, created_at
                                ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                                (
                                    pearl_id, tid, m["mol_id"], m["name"], m["smiles"], m["source"],
                                    m["clinical_phase"], cons, c1, c2, vr["max_tanimoto"], m["qed"],
                                    n_pc, n_pol, res_str, pose_rel, datetime.now(timezone.utc).isoformat(),
                                ),
                            )
                            sub_path = export_submission(tid, m, vr, ROOT_DIR / "docs" / pose_rel, args.node_name)
                            batch_submissions.append(sub_path)
                            n_pearls += 1
                            uploaded = False
                            if not args.no_desk:
                                try:
                                    sub_payload = json.loads(sub_path.read_text(encoding="utf-8"))
                                    if submit_candidate_to_desk(sub_payload, state_dir=STATE_DIR):
                                        desk_ok += 1
                                        uploaded = True
                                except Exception:
                                    pass
                            print(
                                f"[stage2 {n_s2}/{len(stage2_queue)}] {pearl_id} ({m['name']} | {m['clinical_phase']}) "
                                f"-> PASS_PEARL ({float(cons):.3f} kcal/mol) [desk={uploaded}]"
                            )

                        conn.commit()
                        if time.time() - t0 >= max_seconds:
                            for pending_fut in s2_futs:
                                pending_fut.cancel()
                            print(f"[stage2] Time budget reached ({n_s2}/{len(stage2_queue)} verified); stopping batch cleanly.")
                            break

                    if batch_submissions and not args.no_desk:
                        if desk_ok == len(batch_submissions):
                            print(f"[desk] Uploaded {desk_ok}/{len(batch_submissions)} PASS_PEARL submission(s) to Desk")
                        else:
                            print(f"[desk] Warning: only {desk_ok}/{len(batch_submissions)} PASS_PEARL submission(s) uploaded to Desk")
                    if args.auto_submit and batch_submissions:
                        for sp_json in batch_submissions:
                            pending_gh_submissions[sp_json.name] = sp_json
                        flush_gh_submissions(force=False)

                tot_tid = conn.execute(
                    "SELECT COUNT(*), MIN(stage1_kcal) FROM dock_results WHERE target_id=?", (tid,)
                ).fetchone()
                print(
                    f"[{tid} | {cur_shard_name}] +{len(batch)} docked (total={tot_tid[0]:,}, "
                    f"best={tot_tid[1]}) | stage2={n_s2} | new_pearls={n_pearls} | elapsed={time.time()-t0:.1f}s"
                )

                if not args.no_desk and (len(undocked) <= len(batch)):
                    complete_shard(tid, cur_shard_name, tot_tid[0], state_dir=STATE_DIR)

                if not args.no_desk:
                    tid_pearls = conn.execute(
                        "SELECT COUNT(*) FROM pearls WHERE target_id=?", (tid,)
                    ).fetchone()[0]
                    report_target_progress(
                        target_id=tid,
                        docked_count=tot_tid[0],
                        pearls_count=tid_pearls,
                        node_name=args.node_name,
                        state_dir=STATE_DIR,
                    )
                    total_docked_all = conn.execute("SELECT COUNT(*) FROM dock_results").fetchone()[0]
                    total_pearls_all = conn.execute("SELECT COUNT(*) FROM pearls").fetchone()[0]
                    hb_state.update({
                        "target_id": tid,
                        "shard": cur_shard_name,
                        "docked_count": total_docked_all,
                        "pearls_count": total_pearls_all,
                    })
                    if time.time() - last_beat_ts >= 30.0 or n_pearls > 0:
                        send_heartbeat(
                            node_name=args.node_name,
                            mode="cpu",
                            cores=args.workers,
                            target_id=tid,
                            shard=cur_shard_name,
                            docked_count=total_docked_all,
                            pearls_count=total_pearls_all,
                            state_dir=STATE_DIR,
                        )
                        last_beat_ts = time.time()

                export_daily_pearl_brief(conn)
                build_site(conn)
                batches_done += 1
                if args.auto_update and _has_remote_update():
                    flush_gh_submissions(force=True)
                    hb_stop.set()
                    conn.close()
                    trigger_auto_update(ROOT_DIR, reason="post-batch")
                if from_policy:
                    break

            if not progressed_any:
                if (
                    args.include_catalog
                    and not args.smoke_test
                    and not args.no_auto_expand
                    and not args.no_desk
                    and args.shards in ("auto", "all")
                ):
                    try:
                        new_paths = build_next_chembl_shards(count=2, shard_size=5000)
                        added = 0
                        for np_path in new_paths:
                            if np_path.name not in shard_by_name:
                                shards.append(np_path)
                                shard_by_name[np_path.name] = np_path
                                added += 1
                        if added > 0:
                            print(f"[auto-expand] Added {added} fresh ChEMBL shard(s) -> total={len(shards)}")
                            continue
                    except Exception as exc:
                        print(f"[auto-expand] Skipped cleanly: {exc}")
                if not args.include_catalog and not args.smoke_test and time.time() - t0 < max_seconds:
                    hb_state["shard"] = "idle:clinical-sweep-done"
                    print(f"[dispatch] All clinical shards done for active targets — sleeping {idle_sleep_s}s (0% CPU)...")
                    if not args.no_desk and time.time() - last_beat_ts >= 30.0:
                        send_heartbeat(
                            node_name=args.node_name,
                            mode="cpu",
                            cores=args.workers,
                            target_id=hb_state["target_id"],
                            shard=hb_state["shard"],
                            docked_count=hb_state["docked_count"],
                            pearls_count=hb_state["pearls_count"],
                            state_dir=STATE_DIR,
                        )
                        last_beat_ts = time.time()
                    sleep_left = min(float(idle_sleep_s), max(0.0, max_seconds - (time.time() - t0)))
                    while sleep_left > 0 and time.time() - t0 < max_seconds:
                        time.sleep(min(5.0, sleep_left))
                        sleep_left -= 5.0
                    if args.auto_update and _has_remote_update():
                        flush_gh_submissions(force=True)
                        hb_stop.set()
                        conn.close()
                        trigger_auto_update(ROOT_DIR, reason="idle-wake")
                    continue
                break
            if args.smoke_test:
                break

    flush_gh_submissions(force=True)
    hb_stop.set()
    export_daily_pearl_brief(conn)
    build_site(conn)
    print(f"[done] Checkpoint + 3D site updated in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

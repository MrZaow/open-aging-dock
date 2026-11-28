"""Live CLI status dashboard for OpenAgingDock."""

from __future__ import annotations

import os

os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import json
import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
TARGETS_DIR = ROOT_DIR / "targets"
SHARDS_DIR = ROOT_DIR / "data" / "shards"
RESULTS_DIR = ROOT_DIR / "results"
DOSSIERS_DIR = ROOT_DIR / "dossiers"
DB_PATH = RESULTS_DIR / "open_aging_dock.db"


def main() -> None:
    print("=== OPENAGINGDOCK — STATUS ===")
    shards = sorted(SHARDS_DIR.glob("shard_*.tsv")) if SHARDS_DIR.exists() else []
    print(f"[Library] {len(shards)} shards in data/shards/")

    for t_dir in sorted(TARGETS_DIR.iterdir()):
        tj = t_dir / "target.json"
        if not tj.exists():
            continue
        m = json.loads(tj.read_text(encoding="utf-8"))
        print(
            f"[Target {m['target_id']}] benchmark_passed={m.get('benchmark_passed')} | "
            f"AUROC={m.get('auroc')} | EF10={m.get('ef10')}x | "
            f"pearl_cutoff={m.get('pearl_affinity_cutoff')} kcal/mol"
        )

    if not DB_PATH.exists():
        print("[Database] Not initialized yet.")
        return

    conn = sqlite3.connect(DB_PATH)
    tot = conn.execute("SELECT COUNT(*) FROM dock_results").fetchone()[0]
    tot_pearls = conn.execute("SELECT COUNT(*) FROM pearls").fetchone()[0]
    print(f"[Database] Total docked={tot:,} | Verified Pearls={tot_pearls:,}")

    for t_dir in sorted(TARGETS_DIR.iterdir()):
        tj = t_dir / "target.json"
        if not tj.exists():
            continue
        tid = t_dir.name
        cnt, best_s1 = conn.execute(
            "SELECT COUNT(*), MIN(stage1_kcal) FROM dock_results WHERE target_id=?", (tid,)
        ).fetchone()
        print(f"\n-- {tid}: {cnt:,} docked (best Stage1={best_s1} kcal/mol) --")
        for r in conn.execute(
            """SELECT name, clinical_phase, COALESCE(consensus_kcal, stage1_kcal),
                      max_tanimoto, qed, status
               FROM dock_results
               WHERE target_id=? AND stage1_kcal IS NOT NULL
               ORDER BY COALESCE(consensus_kcal, stage1_kcal) ASC LIMIT 5""",
            (tid,),
        ):
            print(f"  {r[0]:24s} | {r[1]:12s} | {r[2]:6.2f} kcal/mol | tan={r[3]:.3f} | QED={r[4]:.2f} | {r[5]}")

    dossiers = list(DOSSIERS_DIR.glob("*.md")) if DOSSIERS_DIR.exists() else []
    print(f"\n[Audited Dossiers] {len(dossiers)} in dossiers/")


if __name__ == "__main__":
    main()

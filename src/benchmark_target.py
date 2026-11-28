"""Blind ChEMBL active-vs-decoy benchmark verifier for each 3D aging target."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import math
import numpy as np
from rdkit import Chem, DataStructs

def _rankdata(x: np.ndarray) -> np.ndarray:
    """Average-tie rankdata in pure NumPy."""
    order = np.argsort(x, kind="mergesort")
    sx = x[order]
    n = len(x)
    ranks = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i + 1
        while j < n and sx[j] == sx[i]:
            j += 1
        avg_rank = 0.5 * (i + 1 + j)
        ranks[order[i:j]] = avg_rank
        i = j
    return ranks


def compute_auroc_and_mwu(labels: np.ndarray, scores: np.ndarray) -> tuple[float, float, float]:
    """Pure-NumPy ROC AUC and one-sided Mann-Whitney U p-value."""
    n1 = int((labels == 1).sum())
    n0 = int((labels == 0).sum())
    if n1 == 0 or n0 == 0:
        return 0.5, 0.0, 1.0
    ranks = _rankdata(scores)
    r1 = float(ranks[labels == 1].sum())
    u1 = r1 - n1 * (n1 + 1) / 2.0
    auroc = float(u1 / (n1 * n0))
    mu = n1 * n0 / 2.0
    sigma = math.sqrt(n1 * n0 * (n1 + n0 + 1) / 12.0)
    z = (u1 - mu - 0.5) / max(sigma, 1e-12)
    p = 0.5 * math.erfc(z / math.sqrt(2.0))
    return auroc, float(u1), float(p)


def compute_auroc(labels: np.ndarray, scores: np.ndarray) -> float:
    return compute_auroc_and_mwu(labels, scores)[0]

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from dock_core import (
    max_tanimoto_to_fps,
    morgan_fp,
    prepare_ligand_pdbqt,
    resolve_vina_exe,
    run_vina_dock,
    standardize_and_profile,
)

TARGETS_DIR = ROOT_DIR / "targets"
VINA_EXE = resolve_vina_exe(ROOT_DIR)
BROAD_SAMPLES = Path(
    os.environ.get(
        "OAD_BROAD_SAMPLES",
        str(ROOT_DIR.parent / "aging_repurpose" / "data" / "raw" / "repurposing_samples_20200324.txt"),
    )
)


def select_diverse_actives(actives: list[dict], max_n: int = 25, sim_cap: float = 0.65) -> list[dict]:
    """Greedy diversity selection of potent IC50 <= 500 nM actives."""
    pool = [a for a in actives if a["ic50_nM"] <= 500.0]
    if len(pool) < 15:
        pool = actives
    selected: list[dict] = []
    sel_fps = []
    for a in pool:
        fp = DataStructs.CreateFromBitString(a["fp_bitstring"])
        if sel_fps:
            max_sim = max(DataStructs.BulkTanimotoSimilarity(fp, sel_fps))
            if max_sim >= sim_cap:
                continue
        selected.append(a)
        sel_fps.append(fp)
        if len(selected) >= max_n:
            break
    return selected


def sample_matched_decoys(
    actives: list[dict],
    all_known_fps: list,
    n_decoys: int = 75,
    seed: int = 42,
) -> list[dict]:
    """Sample property-matched, structurally novel decoys from Broad Repurposing Hub."""
    decoy_src = BROAD_SAMPLES if BROAD_SAMPLES.exists() else (ROOT_DIR / "data" / "shards" / "shard_000_approved.tsv")
    lines = [
        l for l in decoy_src.read_text(encoding="utf-8", errors="replace").splitlines()
        if l.strip() and not l.startswith("!")
    ]
    reader = csv.DictReader(lines, delimiter="\t")
    seen_ik = set()
    candidates = []
    for row in reader:
        smi = (row.get("smiles") or "").strip()
        if not smi:
            continue
        mol, prof = standardize_and_profile(smi)
        if mol is None or prof["pains_count"] > 0 or prof["rotb"] > 8 or prof["mw"] > 520:
            continue
        ik = prof["inchi_key"]
        if ik in seen_ik:
            continue
        seen_ik.add(ik)
        if max_tanimoto_to_fps(mol, all_known_fps) >= 0.30:
            continue
        candidates.append({
            "id": (row.get("pert_iname") or row.get("name") or row.get("mol_id") or ik)[:32],
            "smiles": prof["canonical_smiles"],
            "mw": prof["mw"],
            "clogp": prof["clogp"],
            "hbd": prof["hbd"],
        })

    rng = np.random.default_rng(seed)
    rng.shuffle(candidates)
    used_idx: set[int] = set()
    decoys: list[dict] = []
    per_active = max(1, n_decoys // max(len(actives), 1))

    for act in actives:
        matched = 0
        for idx, c in enumerate(candidates):
            if idx in used_idx:
                continue
            if (
                abs(c["mw"] - act["mw"]) <= 60.0
                and abs(c["clogp"] - act["clogp"]) <= 1.2
                and abs(c["hbd"] - act["hbd"]) <= 1
            ):
                used_idx.add(idx)
                decoys.append({**c, "label": 0})
                matched += 1
                if matched >= per_active or len(decoys) >= n_decoys:
                    break
        if len(decoys) >= n_decoys:
            break

    # Top up if needed with remaining property-reasonable decoys
    for idx, c in enumerate(candidates):
        if len(decoys) >= n_decoys:
            break
        if idx not in used_idx and 200 <= c["mw"] <= 520:
            used_idx.add(idx)
            decoys.append({**c, "label": 0})
    return decoys


def dock_benchmark_item(args: tuple) -> dict | None:
    """Top-level worker: dock one benchmark molecule across all conformations."""
    item, confs = args
    mol = Chem.MolFromSmiles(item["smiles"])
    if mol is None:
        return None
    pdbqt_str, err = prepare_ligand_pdbqt(mol, seed=42)
    if not pdbqt_str:
        return None

    conf_scores = {}
    for conf in confs:
        dk = run_vina_dock(
            VINA_EXE,
            ROOT_DIR / conf["receptor_pdbqt"],
            pdbqt_str,
            conf["box"],
            exhaustiveness=4,
            seed=42,
            cpu=1,
            timeout_s=90,
        )
        if not dk["ok"]:
            return None
        conf_scores[conf["pdb_id"]] = dk["affinity_kcal"]

    vals = list(conf_scores.values())
    return {
        "id": item["id"],
        "label": item["label"],
        "ic50_nM": item.get("ic50_nM"),
        "conf_scores": conf_scores,
        "mean_kcal": float(sum(vals) / len(vals)),
        "worst_kcal": float(max(vals)),
    }


def enrichment_factor(labels: np.ndarray, scores: np.ndarray, frac: float) -> tuple[float, int]:
    """Compute EF at top `frac` (higher score = better, i.e., -kcal/mol)."""
    n = len(labels)
    k = max(1, int(round(n * frac)))
    order = np.argsort(-scores, kind="mergesort")
    hits = int(labels[order[:k]].sum())
    base_rate = labels.sum() / max(n, 1)
    return float((hits / k) / max(base_rate, 1e-9)), hits


def benchmark_one_target(tid: str, workers: int, max_actives: int = 20) -> dict:
    t_dir = TARGETS_DIR / tid
    meta = json.loads((t_dir / "target.json").read_text(encoding="utf-8"))
    all_actives = json.loads((t_dir / "known_actives.json").read_text(encoding="utf-8"))
    all_fps = [DataStructs.CreateFromBitString(a["fp_bitstring"]) for a in all_actives]

    sel_actives = select_diverse_actives(all_actives, max_n=max_actives, sim_cap=0.65)
    decoys = sample_matched_decoys(sel_actives, all_fps, n_decoys=len(sel_actives) * 2, seed=42)

    items = [
        {"id": a["chembl_id"], "smiles": a["smiles"], "label": 1, "ic50_nM": a["ic50_nM"]}
        for a in sel_actives
    ] + decoys

    print(f"[benchmark {tid}] Docking {len(sel_actives)} diverse actives + {len(decoys)} decoys on {workers} cores...")
    results: list[dict] = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(dock_benchmark_item, (it, meta["conformations"])) for it in items]
        for fut in as_completed(futs):
            try:
                res = fut.result()
                if res is not None:
                    results.append(res)
            except Exception as exc:
                print(f"  [warn] benchmark item skipped: {exc}")

    labels = np.array([r["label"] for r in results], dtype=np.int32)
    neg_mean = np.array([-r["mean_kcal"] for r in results], dtype=np.float64)
    neg_worst = np.array([-r["worst_kcal"] for r in results], dtype=np.float64)

    auroc_mean, u_stat, mw_p = compute_auroc_and_mwu(labels, neg_mean)
    auroc_worst = compute_auroc(labels, neg_worst)
    ef5, hits5 = enrichment_factor(labels, neg_mean, 0.05)
    ef10, hits10 = enrichment_factor(labels, neg_mean, 0.10)

    act_means = np.array([r["mean_kcal"] for r in results if r["label"] == 1])
    dec_means = np.array([r["mean_kcal"] for r in results if r["label"] == 0])
    # Top-quartile threshold of true ChEMBL nanomolar actives (lower kcal/mol = stronger)
    pearl_cutoff = round(float(np.percentile(act_means, 25)), 2)

    per_conf = {}
    for conf in meta["conformations"]:
        pid = conf["pdb_id"]
        sc = np.array([-r["conf_scores"][pid] for r in results], dtype=np.float64)
        per_conf[pid] = {
            "auroc": round(compute_auroc(labels, sc), 4),
            "ef10": round(enrichment_factor(labels, sc, 0.10)[0], 2),
        }

    passed = auroc_mean >= 0.70 and float(mw_p) < 0.01
    report = {
        "target_id": tid,
        "n_actives_docked": int(labels.sum()),
        "n_decoys_docked": int((labels == 0).sum()),
        "auroc_ensemble_mean": round(auroc_mean, 4),
        "auroc_ensemble_worst": round(auroc_worst, 4),
        "mann_whitney_u": float(u_stat),
        "mann_whitney_p": float(mw_p),
        "ef5": round(ef5, 2),
        "hits5": hits5,
        "ef10": round(ef10, 2),
        "hits10": hits10,
        "actives_median_kcal": round(float(np.median(act_means)), 2),
        "decoys_median_kcal": round(float(np.median(dec_means)), 2),
        "pearl_affinity_cutoff": pearl_cutoff,
        "per_conformation": per_conf,
        "benchmark_passed": passed,
    }
    (t_dir / "benchmark.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    md = [
        f"# Blind Benchmark: `{tid}` ({meta['name']})",
        "",
        f"- **Docked**: {report['n_actives_docked']} diverse ChEMBL actives vs {report['n_decoys_docked']} matched decoys",
        f"- **Ensemble Mean AUROC**: **{report['auroc_ensemble_mean']:.4f}** (Mann-Whitney $p = {report['mann_whitney_p']:.2e}$)",
        f"- **EF5% / EF10%**: {report['ef5']:.2f}x ({hits5} hits) / {report['ef10']:.2f}x ({hits10} hits)",
        f"- **Medians**: Actives `{report['actives_median_kcal']} kcal/mol` vs Decoys `{report['decoys_median_kcal']} kcal/mol`",
        f"- **Calibrated Pearl Cutoff (Q25 of actives)**: `{pearl_cutoff} kcal/mol`",
        f"- **Gate Passed**: `{passed}`",
        "",
        "## Per-Conformation",
        "| PDB | AUROC | EF10% |",
        "| :--- | :---: | :---: |",
    ]
    for pid, vals in per_conf.items():
        md.append(f"| `{pid}` | {vals['auroc']:.4f} | {vals['ef10']:.2f}x |")
    (t_dir / "benchmark.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    meta["benchmark_passed"] = passed
    meta["auroc"] = report["auroc_ensemble_mean"]
    meta["ef10"] = report["ef10"]
    meta["pearl_affinity_cutoff"] = pearl_cutoff
    (t_dir / "target.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(
        f"[benchmark {tid}] AUROC={auroc_mean:.4f} (p={mw_p:.2e}) | "
        f"EF10={ef10:.2f}x | cutoff={pearl_cutoff} kcal/mol | passed={passed}"
    )
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run blind ChEMBL active-vs-decoy benchmark.")
    parser.add_argument("--targets", default="all", help="Comma-separated target IDs or 'all'")
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    parser.add_argument("--max-actives", type=int, default=20)
    args = parser.parse_args()
    all_tids = [d.name for d in sorted(TARGETS_DIR.iterdir()) if (d / "target.json").exists()]
    selected = all_tids if args.targets == "all" else [t.strip() for t in args.targets.split(",") if t.strip()]
    for tid in selected:
        benchmark_one_target(tid, args.workers, max_actives=args.max_actives)


if __name__ == "__main__":
    main()

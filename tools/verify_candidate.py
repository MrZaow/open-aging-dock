"""Deterministic 3D candidate verifier (CI-ready equivalent of Lean check)."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import sys
from pathlib import Path

from rdkit import DataStructs

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from dock_core import (
    compute_3d_contacts,
    max_tanimoto_to_fps,
    prepare_ligand_pdbqt,
    resolve_vina_exe,
    run_vina_dock,
    standardize_and_profile,
)

TARGETS_DIR = ROOT_DIR / "targets"
VINA_EXE = resolve_vina_exe(ROOT_DIR)


def load_known_fps(actives_path: Path) -> list:
    """Reconstruct RDKit ExplicitBitVect fingerprints from known_actives.json."""
    data = json.loads(actives_path.read_text(encoding="utf-8"))
    fps = []
    for rec in data:
        bs = rec.get("fp_bitstring")
        if bs:
            fps.append(DataStructs.CreateFromBitString(bs))
    return fps


def verify_candidate(
    target_id: str,
    smiles: str,
    name: str = "",
    source_id: str = "",
    exhaustiveness: int = 12,
    save_pose: Path | None = None,
    timeout_s: int = 300,
) -> dict:
    """Run full deterministic 3D verification for a candidate SMILES on `target_id`."""
    t_dir = TARGETS_DIR / target_id
    meta = json.loads((t_dir / "target.json").read_text(encoding="utf-8"))
    known_fps = load_known_fps(t_dir / "known_actives.json")

    mol, prof = standardize_and_profile(smiles)
    if mol is None:
        return {"verdict": "FAIL_INVALID_MOL", "details": prof}

    if prof["pains_count"] > 0 or prof["mw"] < 180 or prof["mw"] > 560 or prof["rotb"] > 9:
        return {
            "verdict": "FAIL_ADMET",
            "profile": prof,
            "reason": "Failed PAINS or drug-like MW/RotB filter",
        }

    max_tan = round(max_tanimoto_to_fps(mol, known_fps), 4)
    if max_tan >= 0.40:
        return {
            "verdict": "FAIL_NOVELTY",
            "profile": prof,
            "max_tanimoto": max_tan,
            "reason": f"Too similar to known ChEMBL active (Tanimoto={max_tan:.3f} >= 0.40)",
        }

    pdbqt_str, err = prepare_ligand_pdbqt(mol, seed=42)
    if not pdbqt_str:
        return {"verdict": "FAIL_3D_PREP", "profile": prof, "reason": err}

    conf_results = []
    best_pose_pdbqt = ""
    best_kcal = 999.0
    best_contacts = None

    for conf in meta["conformations"]:
        rec_pdbqt = ROOT_DIR / conf["receptor_pdbqt"]
        rec_pdb = ROOT_DIR / conf["receptor_pdb"]
        dk = run_vina_dock(
            VINA_EXE,
            rec_pdbqt,
            pdbqt_str,
            conf["box"],
            exhaustiveness=exhaustiveness,
            seed=42,
            cpu=1,
            timeout_s=timeout_s,
        )
        if not dk["ok"]:
            return {"verdict": "FAIL_VINA", "profile": prof, "reason": dk["error"]}

        contacts = compute_3d_contacts(rec_pdb, dk["pose_pdbqt"], conf["pocket_residues"])
        conf_results.append({
            "pdb_id": conf["pdb_id"],
            "affinity_kcal": dk["affinity_kcal"],
            **contacts,
        })
        if dk["affinity_kcal"] < best_kcal:
            best_kcal = dk["affinity_kcal"]
            best_pose_pdbqt = dk["pose_pdbqt"]
            best_contacts = contacts

    scores = [c["affinity_kcal"] for c in conf_results]
    consensus_kcal = round(float(sum(scores) / len(scores)), 3)
    worst_kcal = round(float(max(scores)), 3)
    min_contacts = min(c["n_pocket_contacts"] for c in conf_results)
    min_polar = min(c["n_polar_contacts"] for c in conf_results)

    cutoff = float(meta.get("pearl_affinity_cutoff", -8.5))
    if consensus_kcal <= cutoff and min_contacts >= 6 and min_polar >= 1:
        verdict = "PASS_PEARL"
    elif consensus_kcal <= cutoff + 0.5 and min_contacts >= 5:
        verdict = "PASS_STRONG_HIT"
    else:
        verdict = "FAIL_AFFINITY_OR_CONTACTS"

    if save_pose and best_pose_pdbqt and verdict.startswith("PASS_"):
        save_pose.parent.mkdir(parents=True, exist_ok=True)
        save_pose.write_text(best_pose_pdbqt, encoding="utf-8")

    return {
        "verdict": verdict,
        "target_id": target_id,
        "name": name,
        "source_id": source_id,
        "cutoff_kcal": cutoff,
        "consensus_kcal": consensus_kcal,
        "worst_conf_kcal": worst_kcal,
        "max_tanimoto": max_tan,
        "min_pocket_contacts": min_contacts,
        "min_polar_contacts": min_polar,
        "best_pose_contacts": best_contacts,
        "conformations": conf_results,
        "profile": prof,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic 3D verifier for OpenAgingDock candidates.")
    parser.add_argument("--target", required=True, help="Target ID (e.g. 15pgdh, cgas)")
    parser.add_argument("--smiles", required=True, help="Candidate SMILES string")
    parser.add_argument("--name", default="", help="Optional molecule name")
    parser.add_argument("--source-id", default="", help="Optional catalog/ChEMBL ID")
    parser.add_argument("--exhaustiveness", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--save-pose", type=str, default="", help="Optional path to save top pose PDBQT")
    args = parser.parse_args()

    res = verify_candidate(
        target_id=args.target,
        smiles=args.smiles,
        name=args.name,
        source_id=args.source_id,
        exhaustiveness=args.exhaustiveness,
        save_pose=Path(args.save_pose) if args.save_pose else None,
        timeout_s=args.timeout,
    )
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["verdict"].startswith("PASS_") else 1)


if __name__ == "__main__":
    main()

"""Build sharded purchasable/approved small-molecule libraries for 24/7 3D docking."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import csv
import gzip
import sys
from pathlib import Path

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from dock_core import standardize_and_profile

RAW_DIR = ROOT_DIR / "data" / "raw"
SHARDS_DIR = ROOT_DIR / "data" / "shards"

BROAD_SAMPLES = Path(
    os.environ.get(
        "OAD_BROAD_SAMPLES",
        str(ROOT_DIR.parent / "aging_repurpose" / "data" / "raw" / "repurposing_samples_20200324.txt"),
    )
)
BROAD_DRUGS = Path(
    os.environ.get(
        "OAD_BROAD_DRUGS",
        str(ROOT_DIR.parent / "aging_repurpose" / "data" / "raw" / "repurposing_drugs_20200324.txt"),
    )
)
CHEMBL_CHEMREPS_URL = "https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/chembl_37_chemreps.txt.gz"


def load_broad_drug_meta() -> dict[str, dict]:
    """Load clinical_phase and MoA map from Broad Repurposing Hub."""
    out: dict[str, dict] = {}
    if not BROAD_DRUGS.exists():
        return out
    lines = [
        l for l in BROAD_DRUGS.read_text(encoding="utf-8", errors="replace").splitlines()
        if l.strip() and not l.startswith("!")
    ]
    for row in csv.DictReader(lines, delimiter="\t"):
        name = (row.get("pert_iname") or "").strip()
        if name:
            out[name.lower()] = {
                "clinical_phase": (row.get("clinical_phase") or "").strip(),
                "moa": (row.get("moa") or "").strip(),
            }
    return out


def build_approved_shard() -> set[str]:
    """Create shard_000_approved.tsv from Broad Repurposing Hub samples (cached if present)."""
    SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = SHARDS_DIR / "shard_000_approved.tsv"
    if out_path.exists() and out_path.stat().st_size > 100_000:
        seen_smi: set[str] = set()
        with out_path.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                seen_smi.add(row["smiles"])
        print(f"[skip] Using cached {out_path.name} ({len(seen_smi):,} molecules)")
        return seen_smi
    drug_meta = load_broad_drug_meta()
    seen_ik: set[str] = set()
    rows: list[list[str]] = []

    lines = [
        l for l in BROAD_SAMPLES.read_text(encoding="utf-8", errors="replace").splitlines()
        if l.strip() and not l.startswith("!")
    ]
    for row in csv.DictReader(lines, delimiter="\t"):
        smi = (row.get("smiles") or "").strip()
        name = (row.get("pert_iname") or "").strip()
        if not smi or not name:
            continue
        mol, prof = standardize_and_profile(smi)
        if mol is None or prof["pains_count"] > 0:
            continue
        if not (180.0 <= prof["mw"] <= 560.0 and prof["rotb"] <= 9):
            continue
        ik = prof["inchi_key"]
        if ik in seen_ik:
            continue
        seen_ik.add(ik)
        dm = drug_meta.get(name.lower(), {})
        phase = dm.get("clinical_phase") or "Preclinical"
        moa = dm.get("moa") or ""
        rows.append([
            f"BROAD_{len(rows) + 1:05d}",
            name.replace("\t", " "),
            prof["canonical_smiles"],
            "BroadHub",
            phase.replace("\t", " "),
            moa.replace("\t", " "),
            str(prof["mw"]),
            str(prof["clogp"]),
            str(prof["qed"]),
            str(prof["rotb"]),
        ])

    # Sort Launched / Phase 3 / Phase 2 first
    phase_rank = {"launched": 0, "phase 3": 1, "phase 2/phase 3": 2, "phase 2": 3, "phase 1/phase 2": 4, "phase 1": 5}
    rows.sort(key=lambda r: (phase_rank.get(r[4].lower(), 9), r[1].lower()))

    with out_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["mol_id", "name", "smiles", "source", "clinical_phase", "moa", "mw", "clogp", "qed", "rotb"])
        w.writerows(rows)

    print(f"[shard_000] Wrote {len(rows):,} drug-like Broad Hub molecules -> {out_path.name}")
    return seen_ik


def ensure_chembl_chemreps() -> Path:
    """Download ChEMBL 37 chemreps (~230 MB gz) once if not already cached."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    dest = RAW_DIR / "chembl_37_chemreps.txt.gz"
    if dest.exists() and dest.stat().st_size > 10_000_000:
        print(f"[skip] Using cached {dest.name} ({dest.stat().st_size / 1e6:.1f} MB)")
        return dest
    print(f"[fetch] Downloading {CHEMBL_CHEMREPS_URL} ...")
    tmp = dest.with_suffix(".gz.part")
    with requests.get(CHEMBL_CHEMREPS_URL, stream=True, timeout=300) as resp:
        resp.raise_for_status()
        with tmp.open("wb") as fh:
            for chunk in resp.iter_content(chunk_size=1024 * 512):
                if chunk:
                    fh.write(chunk)
    tmp.replace(dest)
    print(f"[fetch] Saved {dest.name} ({dest.stat().st_size / 1e6:.1f} MB)")
    return dest


def build_chembl_shards(seen_ik: set[str], max_shards: int, shard_size: int = 10000) -> None:
    """Stream ChEMBL 37 chemreps into clean drug-like 10k-molecule shards."""
    gz_path = ensure_chembl_chemreps()
    shard_idx = 1
    buf: list[list[str]] = []
    total_written = 0

    def flush_shard(idx: int, rows: list[list[str]]) -> None:
        out_path = SHARDS_DIR / f"shard_{idx:03d}.tsv"
        with out_path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(["mol_id", "name", "smiles", "source", "clinical_phase", "moa", "mw", "clogp", "qed", "rotb"])
            w.writerows(rows)
        print(f"[shard_{idx:03d}] Wrote {len(rows):,} molecules")

    with gzip.open(gz_path, "rt", encoding="utf-8", errors="replace") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        id_col = header.index("chembl_id") if "chembl_id" in header else 0
        smi_col = header.index("canonical_smiles") if "canonical_smiles" in header else 1
        for line in fh:
            if shard_idx > max_shards:
                break
            parts = line.rstrip("\n").split("\t")
            if len(parts) <= max(id_col, smi_col):
                continue
            cid = parts[id_col].strip()
            smi = parts[smi_col].strip()
            if not smi or len(smi) > 120:
                continue
            mol, prof = standardize_and_profile(smi, skip_heavy_checks=True)
            if mol is None or prof["pains_count"] > 0 or prof["brenk_count"] > 1:
                continue
            if not (220.0 <= prof["mw"] <= 480.0 and prof["qed"] >= 0.60 and prof["rotb"] <= 8):
                continue
            ik = prof["inchi_key"]
            if ik in seen_ik:
                continue
            seen_ik.add(ik)
            buf.append([
                cid,
                cid,
                prof["canonical_smiles"],
                "ChEMBL37",
                "Catalog",
                "",
                str(prof["mw"]),
                str(prof["clogp"]),
                str(prof["qed"]),
                str(prof["rotb"]),
            ])
            if len(buf) >= shard_size:
                flush_shard(shard_idx, buf)
                total_written += len(buf)
                buf = []
                shard_idx += 1

    if buf and shard_idx <= max_shards:
        flush_shard(shard_idx, buf)
        total_written += len(buf)

    print(f"[done] Total ChEMBL shards written: {min(shard_idx, max_shards)} ({total_written:,} molecules)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build sharded molecule libraries for 3D docking.")
    parser.add_argument("--max-shards", type=int, default=10, help="Number of 10k ChEMBL shards to build.")
    parser.add_argument("--shard-size", type=int, default=10000)
    args = parser.parse_args()
    seen_ik = build_approved_shard()
    if args.max_shards > 0:
        build_chembl_shards(seen_ik, max_shards=args.max_shards, shard_size=args.shard_size)


if __name__ == "__main__":
    main()

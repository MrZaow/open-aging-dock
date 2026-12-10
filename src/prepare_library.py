"""Build sharded purchasable/approved small-molecule libraries for 24/7 3D docking."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import csv
import gzip
import re
import sys
import time
from pathlib import Path

import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from dock_core import ORGANIC_ELEMENTS, standardize_and_profile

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


def build_next_chembl_shards(
    start_index: int | None = None,
    count: int = 2,
    shard_size: int = 5000,
    max_shard_index: int = 200,
) -> list[Path]:
    """Append the next `count` non-overlapping ChEMBL 37 shards after existing shard_*.tsv files."""
    SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    existing_smiles: set[str] = set()
    max_existing_idx = 0
    for sp in sorted(SHARDS_DIR.glob("shard_*.tsv")):
        m = re.match(r"^shard_(\d+)\.tsv$", sp.name)
        if m:
            max_existing_idx = max(max_existing_idx, int(m.group(1)))
        try:
            with sp.open("r", encoding="utf-8", newline="") as fh:
                for row in csv.DictReader(fh, delimiter="\t"):
                    smi = (row.get("smiles") or "").strip()
                    if smi:
                        existing_smiles.add(smi)
        except Exception:
            pass

    cur_idx = start_index if start_index is not None else (max_existing_idx + 1)
    cur_idx = max(1, cur_idx)
    target_end = min(max_shard_index, cur_idx + max(1, count) - 1)
    if cur_idx > target_end:
        return []

    gz_path = ensure_chembl_chemreps()
    written_paths: list[Path] = []
    buf: list[list[str]] = []

    def _flush_atomic(idx: int, rows: list[list[str]]) -> Path:
        out_path = SHARDS_DIR / f"shard_{idx:03d}.tsv"
        tmp_path = SHARDS_DIR / f".shard_{idx:03d}.tsv.tmp"
        with tmp_path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(["mol_id", "name", "smiles", "source", "clinical_phase", "moa", "mw", "clogp", "qed", "rotb"])
            w.writerows(rows)
        tmp_path.replace(out_path)
        print(f"[auto-expand] Wrote {out_path.name} ({len(rows):,} molecules)")
        return out_path

    with gzip.open(gz_path, "rt", encoding="utf-8", errors="replace") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        id_col = header.index("chembl_id") if "chembl_id" in header else 0
        smi_col = header.index("canonical_smiles") if "canonical_smiles" in header else 1
        for line in fh:
            if cur_idx > target_end:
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
            can_smi = prof["canonical_smiles"]
            if can_smi in existing_smiles:
                continue
            existing_smiles.add(can_smi)
            buf.append([
                cid,
                cid,
                can_smi,
                "ChEMBL37",
                "Catalog",
                "",
                str(prof["mw"]),
                str(prof["clogp"]),
                str(prof["qed"]),
                str(prof["rotb"]),
            ])
            if len(buf) >= shard_size:
                written_paths.append(_flush_atomic(cur_idx, buf))
                buf = []
                cur_idx += 1

    if buf and cur_idx <= target_end:
        written_paths.append(_flush_atomic(cur_idx, buf))

    return written_paths


CHEMBL_CLINICAL_API_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule.json"


def _load_existing_approved_keys() -> tuple[set[str], set[str]]:
    """Load canonical InChIKeys and canonical SMILES from shard_000_approved.tsv."""
    seen_ik: set[str] = set()
    seen_smi: set[str] = set()
    approved_path = SHARDS_DIR / "shard_000_approved.tsv"
    if not approved_path.exists():
        return seen_ik, seen_smi
    with approved_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            smi = (row.get("smiles") or "").strip()
            if not smi:
                continue
            _, prof = standardize_and_profile(smi, skip_heavy_checks=False)
            if "inchi_key" in prof:
                seen_ik.add(prof["inchi_key"])
            if "canonical_smiles" in prof:
                seen_smi.add(prof["canonical_smiles"])
            else:
                seen_smi.add(smi)
    return seen_ik, seen_smi


def build_chembl_clinical_shards() -> tuple[Path, Path]:
    """Fetch all ChEMBL 37 clinical small molecules (max_phase >= 1) into P4 and P1-P3 shards."""
    SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    seen_ik, seen_smi = _load_existing_approved_keys()
    print(f"[clinical] Loaded {len(seen_ik):,} existing BroadHub InChIKeys to deduplicate against.")

    p4_rows: list[list[str]] = []
    p123_rows: list[list[str]] = []
    offset = 0
    limit = 1000
    total_fetched = 0

    while True:
        params = {
            "max_phase__gte": 1,
            "molecule_type": "Small molecule",
            "limit": limit,
            "offset": offset,
        }
        data = None
        last_exc: Exception | None = None
        for attempt in range(3):
            try:
                resp = requests.get(CHEMBL_CLINICAL_API_URL, params=params, timeout=30)
                resp.raise_for_status()
                data = resp.json()
                break
            except Exception as exc:
                last_exc = exc
                time.sleep(2.0 * (attempt + 1))
        if data is None:
            raise RuntimeError(f"ChEMBL clinical API failed at offset={offset}: {last_exc}")

        molecules = data.get("molecules") or []
        if not molecules:
            break
        total_fetched += len(molecules)

        for m in molecules:
            structs = m.get("molecule_structures") or {}
            smi = (structs.get("canonical_smiles") or "").strip()
            if not smi:
                continue
            mol, prof = standardize_and_profile(smi, skip_heavy_checks=False)
            if mol is None or prof.get("pains_count", 0) > 0:
                continue
            if not (180.0 <= prof["mw"] <= 560.0 and prof["rotb"] <= 9):
                continue
            elems = {a.GetSymbol() for a in mol.GetAtoms()}
            if not elems.issubset(ORGANIC_ELEMENTS):
                continue
            ik = prof["inchi_key"]
            can_smi = prof["canonical_smiles"]
            if ik in seen_ik or can_smi in seen_smi:
                continue
            seen_ik.add(ik)
            seen_smi.add(can_smi)

            try:
                mp = float(m.get("max_phase") or 0.0)
            except (TypeError, ValueError):
                mp = 0.0
            if mp < 0.5:
                continue
            if mp >= 3.5:
                phase_label = "Launched"
            elif mp >= 2.5:
                phase_label = "Phase 3"
            elif mp >= 1.5:
                phase_label = "Phase 2"
            else:
                phase_label = "Phase 1"

            mol_id = str(m.get("molecule_chembl_id") or "").strip()
            if not mol_id:
                continue
            name = (m.get("pref_name") or mol_id).strip().replace("\t", " ")
            moa_meta = (
                f"oral={'Y' if m.get('oral') else 'N'}"
                f"|withdrawn={'Y' if m.get('withdrawn_flag') else 'N'}"
                f"|bbw={1 if m.get('black_box_warning') else 0}"
                f"|approved={m.get('first_approval') or ''}"
            )
            row = [
                mol_id,
                name,
                can_smi,
                "ChEMBL37-Clinical",
                phase_label,
                moa_meta,
                str(prof["mw"]),
                str(prof["clogp"]),
                str(prof["qed"]),
                str(prof["rotb"]),
            ]
            if phase_label == "Launched":
                p4_rows.append(row)
            else:
                p123_rows.append(row)

        page_meta = data.get("page_meta") or {}
        next_url = page_meta.get("next")
        print(f"[clinical] offset={offset} fetched={total_fetched} -> P4={len(p4_rows)}, P1-3={len(p123_rows)}")
        if not next_url:
            break
        offset += limit

    p4_rows.sort(key=lambda r: r[1].lower())
    phase_rank = {"Phase 3": 0, "Phase 2": 1, "Phase 1": 2}
    p123_rows.sort(key=lambda r: (phase_rank.get(r[4], 9), r[1].lower()))

    header = ["mol_id", "name", "smiles", "source", "clinical_phase", "moa", "mw", "clogp", "qed", "rotb"]

    def _write_atomic(path: Path, rows: list[list[str]]) -> None:
        tmp = path.with_suffix(".tsv.tmp")
        with tmp.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(header)
            w.writerows(rows)
        tmp.replace(path)

    p4_path = SHARDS_DIR / "shard_000_clinical_p4.tsv"
    p123_path = SHARDS_DIR / "shard_000_clinical_p123.tsv"
    _write_atomic(p4_path, p4_rows)
    _write_atomic(p123_path, p123_rows)
    print(f"[clinical] Wrote {len(p4_rows):,} Launched -> {p4_path.name} and {len(p123_rows):,} Phase 1-3 -> {p123_path.name}")
    return p4_path, p123_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build sharded molecule libraries for 3D docking.")
    parser.add_argument("--max-shards", type=int, default=10, help="Number of 10k ChEMBL shards to build.")
    parser.add_argument("--shard-size", type=int, default=10000)
    parser.add_argument("--next-chembl-shards", type=int, default=0, help="Append N new non-overlapping ChEMBL shards cleanly.")
    parser.add_argument("--auto-shard-size", type=int, default=5000)
    parser.add_argument("--clinical-shards", action="store_true", help="Build ChEMBL 37 clinical repurposing shards (Launched + Phase 1-3).")
    args = parser.parse_args()
    if args.clinical_shards:
        build_chembl_clinical_shards()
        return
    if args.next_chembl_shards > 0:
        build_next_chembl_shards(count=args.next_chembl_shards, shard_size=args.auto_shard_size)
        return
    seen_ik = build_approved_shard()
    if args.max_shards > 0:
        build_chembl_shards(seen_ik, max_shards=args.max_shards, shard_size=args.shard_size)


if __name__ == "__main__":
    main()

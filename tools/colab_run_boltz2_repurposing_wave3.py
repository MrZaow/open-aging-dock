"""Level-3B Boltz-2 Repurposing Wave 3 runner (3 OTC/Natural + 4 Launched + 5 Phase 3 + 1 NNMT control) on Google Colab T4."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent

AA3_TO_1: dict[str, str] = {
    "ALA": "A",
    "ARG": "R",
    "ASN": "N",
    "ASP": "D",
    "CYS": "C",
    "GLN": "Q",
    "GLU": "E",
    "GLY": "G",
    "HIS": "H",
    "ILE": "I",
    "LEU": "L",
    "LYS": "K",
    "MET": "M",
    "PHE": "F",
    "PRO": "P",
    "SER": "S",
    "THR": "T",
    "TRP": "W",
    "TYR": "Y",
    "VAL": "V",
    "MSE": "M",
    "HID": "H",
    "HIE": "H",
    "HIP": "H",
    "CYX": "C",
    "ASH": "D",
    "GLH": "E",
}

TARGET_CONFIGS: dict[str, dict[str, Any]] = {
    "15pgdh": {"pdb_id": "9PFL", "cofactor": "NAD"},
    "nnmt": {"pdb_id": "9GVW", "cofactor": "SAH"},
    "nlrp3": {"pdb_id": "7ALV", "cofactor": "ADP"},
    "maob": {"pdb_id": "2V5Z", "cofactor": "FAD"},
    "rock2": {"pdb_id": "8X92", "cofactor": None},
    "ephx2": {"pdb_id": "8QZD", "cofactor": None},
}

# (key, target_id, label, phase, is_control, smiles)
CANDIDATES: list[tuple[str, str, str, str, bool, str]] = [
    ("CTRL_nnmt_CHEMBL5194905", "nnmt", "CHEMBL5194905 (1.1nM)", "Control", True, "Cc1ccc2c(c1)cc([C@H]1C[C@H](n3nc(C)cc3CN)CN1C(=O)c1cnc3[nH]c(C)cc3c1)n2Cc1ccc(Cl)cc1"),
    ("nlrp3_withanolide_a", "nlrp3", "withanolide a", "OTC/Nutra", False, "CC1=C(C)C(=O)O[C@@H]([C@](C)(O)[C@H]2CC[C@H]3[C@@H]4[C@@H]5O[C@@H]5[C@@]5(O)CC=CC(=O)[C@]5(C)[C@H]4CC[C@]23C)C1"),
    ("nnmt_3-BUTYLIDENEPHTHALIDE", "nnmt", "3-BUTYLIDENEPHTHALIDE", "OTC/Nutra", False, "CCC/C=C1/OC(=O)c2ccccc21"),
    ("15pgdh_Bisdemethoxycurcumin", "15pgdh", "Bisdemethoxycurcumin", "OTC/Nutra", False, "O=C(/C=C/c1ccc(O)cc1)CC(=O)/C=C/c1ccc(O)cc1"),
    ("ephx2_VIBEGRON", "ephx2", "VIBEGRON", "Launched", False, "O=C(Nc1ccc(C[C@@H]2CC[C@H]([C@H](O)c3ccccc3)N2)cc1)[C@@H]1CCc2nccc(=O)n21"),
    ("ephx2_UBROGEPANT", "ephx2", "UBROGEPANT", "Launched", False, "C[C@@H]1[C@H](c2ccccc2)C[C@H](NC(=O)c2cnc3c(c2)C[C@@]2(C3)C(=O)Nc3ncccc32)C(=O)N1CC(F)(F)F"),
    ("ephx2_BICTEGRAVIR", "ephx2", "bictegravir", "Launched", False, "O=C(NCc1c(F)cc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@H]3CC[C@H](C3)O[C@@H]1C2"),
    ("15pgdh_KD025", "15pgdh", "KD025", "Launched", False, "CC(C)NC(=O)COc1cccc(-c2nc(Nc3ccc4n[nH]cc4c3)c3ccccc3n2)c1"),
    ("ephx2_ELENBECESTAT", "ephx2", "ELENBECESTAT", "Phase 3", False, "C[C@H]1OC[C@]2(c3cc(NC(=O)c4cnc(C(F)F)cn4)ccc3F)N=C(N)SC[C@H]12"),
    ("rock2_ENSITRELVIR", "rock2", "ENSITRELVIR", "Phase 3", False, "Cn1cnc(Cn2c(=O)[nH]/c(=N\\c3cc4cn(C)nc4cc3Cl)n(Cc3cc(F)c(F)cc3F)c2=O)n1"),
    ("rock2_OCEDURENONE", "rock2", "OCEDURENONE", "Phase 3", False, "N#Cc1ccc(N2N=C3c4ccc(C(=O)N5CCC(O)CC5)nc4CC[C@@H]3[C@@H]2C2CCCC2)cc1Cl"),
    ("rock2_TINLAREBANT", "rock2", "TINLAREBANT", "Phase 3", False, "CC(=O)N1CCc2c(C(=O)N3CCC(c4ccc(F)c(F)c4C(F)(F)F)CC3)n[nH]c2C1"),
    ("rock2_MK-0557", "rock2", "MK-0557", "Phase 3", False, "O=C1O[C@]2(CC[C@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21"),
]


def _extract_pdb_sequence(pdb_path: Path) -> str:
    """Extract 1-letter protein sequence from ATOM CA records in pure stdlib."""
    if not pdb_path.exists():
        raise FileNotFoundError(f"Receptor PDB not found: {pdb_path}")
    seq: list[str] = []
    seen_res: set[tuple[str, str, str]] = set()
    for line in pdb_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("ATOM  "):
            continue
        if line[12:16].strip() != "CA":
            continue
        resname = line[17:20].strip().upper()
        if resname not in AA3_TO_1:
            continue
        chain = line[21:22]
        resseq = line[22:26].strip()
        icode = line[26:27].strip()
        key = (chain, resseq, icode)
        if key in seen_res:
            continue
        seen_res.add(key)
        seq.append(AA3_TO_1[resname])
    return "".join(seq)


def _dump_yaml(d: dict[str, Any]) -> str:
    try:
        import yaml

        return yaml.safe_dump(d, sort_keys=False)
    except ImportError:
        return json.dumps(d, indent=2)


def _build_yaml_inputs(in_dir: Path) -> dict[str, str]:
    in_dir.mkdir(parents=True, exist_ok=True)
    sequences: dict[str, str] = {}
    for tid, cfg in TARGET_CONFIGS.items():
        pdb_path = ROOT_DIR / "targets" / tid / f"{cfg['pdb_id']}_receptor.pdb"
        sequences[tid] = _extract_pdb_sequence(pdb_path)

    for key, tid, _label, _phase, _is_ctrl, smi in CANDIDATES:
        cofactor = TARGET_CONFIGS[tid]["cofactor"]
        seq_list: list[dict[str, Any]] = [
            {"protein": {"id": "A", "sequence": sequences[tid]}},
        ]
        if cofactor:
            seq_list.append({"ligand": {"id": "B", "ccd": cofactor}})
            binder_id = "C"
        else:
            binder_id = "B"
        seq_list.append({"ligand": {"id": binder_id, "smiles": smi}})
        spec = {
            "version": 1,
            "sequences": seq_list,
            "properties": [{"affinity": {"binder": binder_id}}],
        }
        (in_dir / f"{key}.yaml").write_text(_dump_yaml(spec), encoding="utf-8")

    return sequences


def _run(cmd: list[str]) -> None:
    print(f"+ {' '.join(cmd)}", flush=True)
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    assert proc.stdout is not None
    for line in proc.stdout:
        print(line, end="", flush=True)
    rc = proc.wait()
    if rc != 0:
        raise subprocess.CalledProcessError(rc, cmd)


def _run_capture(cmd: list[str]) -> tuple[int, str]:
    print(f"+ {' '.join(cmd)}", flush=True)
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    assert proc.stdout is not None
    tail: list[str] = []
    for line in proc.stdout:
        print(line, end="", flush=True)
        tail.append(line)
        if len(tail) > 80:
            tail.pop(0)
    rc = proc.wait()
    return rc, "".join(tail)


def _try_boltz_low_ram(boltz_bin: Path, in_dir: Path, out_dir: Path) -> bool:
    base = [
        str(boltz_bin),
        "predict",
        str(in_dir),
        "--out_dir",
        str(out_dir),
        "--use_msa_server",
        "--recycling_steps",
        "3",
        "--diffusion_samples",
        "1",
    ]
    for extra in (["--num_workers", "0", "--preprocessing-threads", "1"], ["--num_workers", "0"]):
        rc, out_txt = _run_capture(base + extra)
        if rc == 0:
            return True
        if "unrecognized arguments" in out_txt or "No such option" in out_txt:
            continue
        if rc in (-9, 137):
            return False
        raise subprocess.CalledProcessError(rc, base + extra)
    return False


def _run_per_item_fallback(boltz_bin: Path, in_dir: Path, out_dir: Path) -> None:
    """Fallback: run affinity in batches of 1 item reusing existing predictions & MSA."""
    res_dir = out_dir / f"boltz_results_{in_dir.name}"
    pred_root = res_dir / "predictions"
    msa_root = res_dir / "msa"
    single_in = Path("/content/boltz_rep_w3_single_in")
    single_out = Path("/content/boltz_rep_w3_single_out")

    for key, _tid, _label, _phase, _is_ctrl, _smi in CANDIDATES:
        existing_aff = sorted(out_dir.rglob(f"affinity_{key}*.json"))
        if existing_aff:
            print(f"[skip] affinity already present for {key}", flush=True)
            continue

        for d in (single_in, single_out):
            if d.exists():
                shutil.rmtree(d)
            d.mkdir(parents=True, exist_ok=True)

        yaml_src = in_dir / f"{key}.yaml"
        if not yaml_src.exists():
            continue
        shutil.copy2(yaml_src, single_in / f"{key}.yaml")

        s_res = single_out / f"boltz_results_{single_in.name}"
        (s_res / "predictions").mkdir(parents=True, exist_ok=True)
        (s_res / "msa").mkdir(parents=True, exist_ok=True)
        src_pred = pred_root / key
        if src_pred.exists():
            os.symlink(src_pred, s_res / "predictions" / key, target_is_directory=True)
        if msa_root.exists():
            for mf in msa_root.glob(f"{key}*"):
                os.symlink(mf, s_res / "msa" / mf.name)

        rc, _ = _run_capture([
            str(boltz_bin),
            "predict",
            str(single_in),
            "--out_dir",
            str(single_out),
            "--use_msa_server",
            "--recycling_steps",
            "3",
            "--diffusion_samples",
            "1",
            "--num_workers",
            "0",
        ])
        if rc == 0:
            new_pred = s_res / "predictions" / key
            if new_pred.exists():
                src_pred.mkdir(parents=True, exist_ok=True)
                for fn in new_pred.glob("*"):
                    if fn.is_file() and not (src_pred / fn.name).exists():
                        shutil.copy2(fn, src_pred / fn.name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Boltz-2 Repurposing Wave 3 on Google Colab T4.")
    parser.add_argument("--dry-run", action="store_true", help="Build YAML inputs locally and exit without running boltz.")
    args = parser.parse_args()

    if args.dry_run:
        with tempfile.TemporaryDirectory() as tmp:
            in_dir = Path(tmp) / "boltz_rep_w3_in"
            seqs = _build_yaml_inputs(in_dir)
            yamls = sorted(in_dir.glob("*.yaml"))
            print(f"Dry-run OK: {len(yamls)} YAML files generated across {len(seqs)} targets.")
            for tid, seq in seqs.items():
                cof = TARGET_CONFIGS[tid]["cofactor"] or "-"
                print(f"  target={tid:8s} pdb={TARGET_CONFIGS[tid]['pdb_id']} len={len(seq)} cofactor={cof}")
                assert len(seq) > 200, f"Sequence too short for {tid}: {len(seq)}"
            assert len(yamls) == len(CANDIDATES) == 11, f"Expected 11 YAMLs, got {len(yamls)}"
        return

    _run(["nvidia-smi"])

    boltz_bin = Path("/content/boltz_venv/bin/boltz")
    if not boltz_bin.exists():
        uv_bin = shutil.which("uv")
        py312 = shutil.which("python3.12")
        if uv_bin and py312:
            print(f"Creating Python 3.12 venv via uv ({py312})...", flush=True)
            _run([uv_bin, "venv", "--python", py312, "/content/boltz_venv"])
            _run([uv_bin, "pip", "install", "--python", "/content/boltz_venv/bin/python", "boltz", "pyyaml"])
        elif not shutil.which("boltz"):
            print("Installing boltz, pyyaml via pip...", flush=True)
            _run([sys.executable, "-m", "pip", "install", "boltz", "pyyaml"])
            boltz_bin = Path(shutil.which("boltz") or "boltz")

    in_dir = Path("/content/boltz_rep_w3_in")
    out_dir = Path("/content/boltz_rep_w3_out")
    if in_dir.exists():
        shutil.rmtree(in_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    seqs = _build_yaml_inputs(in_dir)
    print(f"Prepared {len(CANDIDATES)} Boltz-2 inputs across {len(seqs)} targets in {in_dir}", flush=True)

    ok = _try_boltz_low_ram(boltz_bin, in_dir, out_dir)
    missing_aff = [k for k, *_ in CANDIDATES if not sorted(out_dir.rglob(f"affinity_{k}*.json"))]
    if (not ok) or missing_aff:
        print(
            f"Running 1-by-1 low-RAM fallback (ok={ok}, missing_affinity={len(missing_aff)})...",
            flush=True,
        )
        _run_per_item_fallback(boltz_bin, in_dir, out_dir)

    rows: list[dict[str, Any]] = []
    compact_rows: list[dict[str, Any]] = []
    for key, tid, label, phase, is_ctrl, smi in CANDIDATES:
        conf_files = sorted(out_dir.rglob(f"confidence_{key}_*.json"))
        aff_files = sorted(out_dir.rglob(f"affinity_{key}*.json"))
        conf = json.loads(conf_files[0].read_text(encoding="utf-8")) if conf_files else {}
        aff = json.loads(aff_files[0].read_text(encoding="utf-8")) if aff_files else {}
        compact = {
            "key": key,
            "target_id": tid,
            "label": label,
            "phase": phase,
            "is_control": is_ctrl,
            "smiles": smi,
            "ipTM": round(float(conf["iptm"]), 4) if "iptm" in conf else None,
            "ligand_ipTM": round(float(conf["ligand_iptm"]), 4) if "ligand_iptm" in conf else None,
            "complex_pLDDT": round(float(conf["complex_plddt"]), 4) if "complex_plddt" in conf else None,
            "confidence_score": round(float(conf["confidence_score"]), 4) if "confidence_score" in conf else None,
            "affinity_pred_logIC50_uM": round(float(aff["affinity_pred_value"]), 4) if "affinity_pred_value" in aff else None,
            "binder_probability": round(float(aff["affinity_probability_binary"]), 4) if "affinity_probability_binary" in aff else None,
        }
        compact_rows.append(compact)
        full_row = dict(compact)
        full_row["raw_confidence"] = conf
        full_row["raw_affinity"] = aff
        rows.append(full_row)

    compact_sorted = sorted(
        compact_rows,
        key=lambda r: (
            r["target_id"],
            -(r["binder_probability"] if r["binder_probability"] is not None else -1.0),
        ),
    )

    print("\n=== Boltz-2 Repurposing Wave 3 Results ===", flush=True)
    print(
        f"{'key':<34} {'target':<8} {'phase':<10} {'ipTM':>7} {'lig_ipTM':>9} {'pLDDT':>7} {'logIC50':>9} {'p_bind':>7}",
        flush=True,
    )
    for r in compact_sorted:
        print(
            f"{r['key']:<34} {r['target_id']:<8} {r['phase']:<10} "
            f"{str(r['ipTM']):>7} {str(r['ligand_ipTM']):>9} {str(r['complex_pLDDT']):>7} "
            f"{str(r['affinity_pred_logIC50_uM']):>9} {str(r['binder_probability']):>7}",
            flush=True,
        )

    out_json = Path("/content/boltz2_repurposing_wave3_results.json")
    out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    compact_json = Path("/content/boltz2_repurposing_wave3_compact.json")
    compact_json.write_text(json.dumps(compact_sorted, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json} and {compact_json}", flush=True)
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compact_sorted, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


if __name__ == "__main__":
    main()

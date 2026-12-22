"""Level-3B Boltz-2 Repurposing Wave 4 runner (13 new clean clinical/launched candidates across ROCK2, NLRP3, EPHX2) on Google Colab T4."""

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
    "rock2": {"pdb_id": "8X92", "cofactor": None},
    "nlrp3": {"pdb_id": "7ALV", "cofactor": "ADP"},
    "ephx2": {"pdb_id": "8QZD", "cofactor": None},
}

# (key, target_id, label, phase, is_control, smiles)
CANDIDATES: list[tuple[str, str, str, str, bool, str]] = [
    ("rock2_JT-001", "rock2", "JT-001", "Phase 3", False, "O=C(Nc1c2c(cc3c1CCC3)CCC2)NS(=O)(=O)c1cnn2c1OCCC2"),
    ("rock2_DELOCAMTEN", "rock2", "DELOCAMTEN", "Phase 2", False, "Cc1ccc(F)c([C@@H]2Nc3[nH]c(=O)n(C4CCOCC4)c(=O)c3C[C@@H]2F)c1"),
    ("rock2_ZATOLMILAST", "rock2", "ZATOLMILAST", "Phase 3", False, "O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1"),
    ("rock2_LORUNDROSTAT", "rock2", "LORUNDROSTAT", "Phase 3", False, "CC(=O)N[C@H]1CC[C@H](NC(=O)CN2CCN(c3nncc(-c4ccc(C)cc4)n3)CC2)CC1"),
    ("rock2_LECOZOTAN", "rock2", "LECOZOTAN", "Phase 3", False, "C[C@H](CN(C(=O)c1ccc(C#N)cc1)c1ccccn1)N1CCN(c2cccc3c2OCCO3)CC1"),
    ("rock2_PIKETOPROFEN", "rock2", "PIKETOPROFEN", "Launched", False, "Cc1ccnc(NC(=O)C(C)c2cccc(C(=O)c3ccccc3)c2)c1"),
    ("rock2_TALNIFLUMATE", "rock2", "TALNIFLUMATE", "Phase 2", False, "O=C1OC(OC(=O)c2cccnc2Nc2cccc(C(F)(F)F)c2)c2ccccc21"),
    ("rock2_INAXAPLIN", "rock2", "INAXAPLIN", "Phase 2", False, "O=C(CCc1c(-c2ccc(F)cc2)[nH]c2c(F)cc(F)cc12)N[C@@H]1C(=O)NC[C@H]1O"),
    ("rock2_LAZUCIRNON", "rock2", "LAZUCIRNON", "Phase 2", False, "Cc1cc(C(=O)N(C)C)cc(NC(=O)[C@H]2CCC(=O)N2C2CCN(Cc3ccc(Cl)c(C)c3)CC2)n1"),
    ("rock2_POSENACAFTOR", "rock2", "POSENACAFTOR", "Phase 2", False, "Cc1c(-c2cc(C(=O)O)c3c(O[C@H](C)C4CCOCC4)ccc(C)c3n2)oc2ccccc12"),
    ("nlrp3_APREPITANT", "nlrp3", "aprepitant", "Launched", False, "C[C@@H](O[C@H]1OCCN(Cc2n[nH]c(=O)[nH]2)[C@H]1c1ccc(F)cc1)c1cc(C(F)(F)F)cc(C(F)(F)F)c1"),
    ("nlrp3_PIKETOPROFEN", "nlrp3", "piketoprofen", "Launched", False, "Cc1ccnc(NC(=O)[C@H](C)c2cccc(C(=O)c3ccccc3)c2)c1"),
    ("ephx2_LINRODOSTAT", "ephx2", "LINRODOSTAT", "Phase 3", False, "C[C@@H](C(=O)Nc1ccc(Cl)cc1)C1CCC(c2ccnc3ccc(F)cc23)CC1"),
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
    single_in = Path("/content/boltz_rep_w4_single_in")
    single_out = Path("/content/boltz_rep_w4_single_out")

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
    parser = argparse.ArgumentParser(description="Run Boltz-2 Repurposing Wave 4 on Google Colab T4.")
    parser.add_argument("--dry-run", action="store_true", help="Build YAML inputs locally and exit without running boltz.")
    args = parser.parse_args()

    if args.dry_run:
        with tempfile.TemporaryDirectory() as tmp:
            in_dir = Path(tmp) / "boltz_rep_w4_in"
            seqs = _build_yaml_inputs(in_dir)
            yamls = sorted(in_dir.glob("*.yaml"))
            print(f"Dry-run OK: {len(yamls)} YAML files generated across {len(seqs)} targets.")
            for tid, seq in seqs.items():
                cof = TARGET_CONFIGS[tid]["cofactor"] or "-"
                print(f"  target={tid:8s} pdb={TARGET_CONFIGS[tid]['pdb_id']} len={len(seq)} cofactor={cof}")
                assert len(seq) > 200, f"Sequence too short for {tid}: {len(seq)}"
            assert len(yamls) == len(CANDIDATES) == 13, f"Expected 13 YAMLs, got {len(yamls)}"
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

    in_dir = Path("/content/boltz_rep_w4_in")
    out_dir = Path("/content/boltz_rep_w4_out")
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

    print("\n=== Boltz-2 Repurposing Wave 4 Results ===", flush=True)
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

    out_json = Path("/content/boltz2_repurposing_wave4_results.json")
    out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    compact_json = Path("/content/boltz2_repurposing_wave4_compact.json")
    compact_json.write_text(json.dumps(compact_sorted, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json} and {compact_json}", flush=True)
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compact_sorted, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


if __name__ == "__main__":
    main()

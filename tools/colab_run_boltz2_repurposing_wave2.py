"""Level-3B Boltz-2 Repurposing Wave 2 runner (9 clean approved/clinical candidates) on Google Colab T4."""

from __future__ import annotations

import argparse
import json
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
    "cd38": {"pdb_id": "4XJT", "cofactor": None},
    "nlrp3": {"pdb_id": "7ALV", "cofactor": "ADP"},
    "ephx2": {"pdb_id": "8QZD", "cofactor": None},
    "hsd11b1": {"pdb_id": "3TFQ", "cofactor": "NAP"},
}

# (key, target_id, label, phase, is_control, smiles)
CANDIDATES: list[tuple[str, str, str, str, bool, str]] = [
    ("hsd11b1_tecovirimat", "hsd11b1", "tecovirimat", "Launched", False, "O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1"),
    ("nlrp3_KD025", "nlrp3", "KD025", "Launched", False, "CC(C)NC(=O)COc1cccc(-c2nc(Nc3ccc4n[nH]cc4c3)c3ccccc3n2)c1"),
    ("nlrp3_ITI214", "nlrp3", "ITI214", "Phase 1/Phase 2", False, "CN1C(=O)c2c(nn(Cc3ccc(-c4cccc(F)n4)cc3)c2Nc2ccccc2)N2C1=N[C@@H]1CCC[C@@H]12"),
    ("nlrp3_PF-04457845", "nlrp3", "PF-04457845", "Phase 2", False, "O=C(Nc1cccnn1)N1CCC(=Cc2cccc(Oc3ccc(C(F)(F)F)cn3)c2)CC1"),
    ("nlrp3_AZD9668", "nlrp3", "AZD9668", "Phase 2", False, "Cc1c(-c2ccnn2C)cc(C(=O)NCc2ccc(S(C)(=O)=O)cn2)c(=O)n1-c1cccc(C(F)(F)F)c1"),
    ("ephx2_MK-0557", "ephx2", "MK-0557", "Phase 3", False, "O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21"),
    ("rock2_USNOFLAST", "rock2", "USNOFLAST", "Phase 2", False, "CN1CCC[C@]1(C)/C=C/S(=O)(=O)NC(=O)Nc1c2c(cc3c1CCC3)CCC2"),
    ("rock2_pranlukast", "rock2", "pranlukast", "Launched", False, "O=C(Nc1cccc2c(=O)cc(-c3nn[nH]n3)oc12)c1ccc(OCCCCc2ccccc2)cc1"),
    ("cd38_bictegravir", "cd38", "bictegravir", "Launched", False, "O=C(NCc1c(F)cc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@H]3CC[C@H](C3)O[C@@H]1C2"),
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


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Boltz-2 Repurposing Wave 2 on Google Colab T4.")
    parser.add_argument("--dry-run", action="store_true", help="Build YAML inputs locally and exit without running boltz.")
    args = parser.parse_args()

    if args.dry_run:
        with tempfile.TemporaryDirectory() as tmp:
            in_dir = Path(tmp) / "boltz_rep_w2_in"
            seqs = _build_yaml_inputs(in_dir)
            yamls = sorted(in_dir.glob("*.yaml"))
            print(f"Dry-run OK: {len(yamls)} YAML files generated across {len(seqs)} targets.")
            for tid, seq in seqs.items():
                cof = TARGET_CONFIGS[tid]["cofactor"] or "-"
                print(f"  target={tid:8s} pdb={TARGET_CONFIGS[tid]['pdb_id']} len={len(seq)} cofactor={cof}")
                assert len(seq) > 200, f"Sequence too short for {tid}: {len(seq)}"
            assert len(yamls) == len(CANDIDATES) == 9, f"Expected 9 YAMLs, got {len(yamls)}"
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

    in_dir = Path("/content/boltz_rep_w2_in")
    out_dir = Path("/content/boltz_rep_w2_out")
    if in_dir.exists():
        shutil.rmtree(in_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    seqs = _build_yaml_inputs(in_dir)
    print(f"Prepared {len(CANDIDATES)} Boltz-2 inputs across {len(seqs)} targets in {in_dir}", flush=True)

    _run([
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
    ])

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

    print("\n=== Boltz-2 Repurposing Wave 2 Results ===", flush=True)
    print(
        f"{'key':<28} {'target':<8} {'phase':<16} {'ipTM':>7} {'lig_ipTM':>9} {'pLDDT':>7} {'logIC50':>9} {'p_bind':>7}",
        flush=True,
    )
    for r in compact_sorted:
        print(
            f"{r['key']:<28} {r['target_id']:<8} {r['phase']:<16} "
            f"{str(r['ipTM']):>7} {str(r['ligand_ipTM']):>9} {str(r['complex_pLDDT']):>7} "
            f"{str(r['affinity_pred_logIC50_uM']):>9} {str(r['binder_probability']):>7}",
            flush=True,
        )

    out_json = Path("/content/boltz2_repurposing_wave2_results.json")
    out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json}", flush=True)
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compact_sorted, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


if __name__ == "__main__":
    main()

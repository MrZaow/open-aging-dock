"""Level-3B Boltz-2 independent AI co-folding + affinity runner on Google Colab T4."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

HPGD_SEQ = (
    "MHVNGKVALVTGAAQGIGRAFAEALLLKGAKVALVDWNLEAGVQCKAALDEQFEPQKTLFIQCDVADQQQ"
    "LRDTFRKVVDHFGRLDILVNNAGVNNEKNWEKTLQINLVSVISGTYLGLDYMSKQNGGEGGIIINMSSLA"
    "GLMPVAQQPVYCASKHGIVGFTRSAALAANLMNSGVRLNAICPGFVNTAILESIEKEENMGQYIEYKDHI"
    "KDMIKYYGILDPPLIANGLITLIEDDALNGAIMKITTSKGIHFQDYDTTPFQAKTQ"
)

CANDIDATES = {
    "SW033291": "CCCCS(=O)C1=C(C2=C(S1)N=C(C=C2C3=CC=CC=C3)C4=CC=CS4)N",
    "AI_PERI_08_COO": "O=C([O-])c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1",
    "AI_PERI_07": "NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1",
    "filgotinib": "O=C(Nc1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1)C1CC1",
    "losmapimod": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
}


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

    try:
        import yaml

        def _dump_yaml(d: dict) -> str:
            return yaml.safe_dump(d, sort_keys=False)
    except ImportError:

        def _dump_yaml(d: dict) -> str:
            return json.dumps(d, indent=2)

    in_dir = Path("/content/boltz_inputs")
    out_dir = Path("/content/boltz_out")
    in_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    for name, smi in CANDIDATES.items():
        spec = {
            "version": 1,
            "sequences": [
                {"protein": {"id": "A", "sequence": HPGD_SEQ}},
                {"ligand": {"id": "B", "ccd": "NAD"}},
                {"ligand": {"id": "C", "smiles": smi}},
            ],
            "properties": [{"affinity": {"binder": "C"}}],
        }
        (in_dir / f"{name}.yaml").write_text(_dump_yaml(spec), encoding="utf-8")

    print(f"Prepared {len(CANDIDATES)} Boltz-2 inputs in {in_dir}", flush=True)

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

    rows = []
    for name in CANDIDATES:
        conf_files = sorted(out_dir.rglob(f"confidence_{name}_*.json"))
        aff_files = sorted(out_dir.rglob(f"affinity_{name}*.json"))
        conf = json.loads(conf_files[0].read_text(encoding="utf-8")) if conf_files else {}
        aff = json.loads(aff_files[0].read_text(encoding="utf-8")) if aff_files else {}
        row = {
            "candidate": name,
            "ipTM": round(float(conf["iptm"]), 4) if "iptm" in conf else None,
            "ligand_ipTM": round(float(conf["ligand_iptm"]), 4) if "ligand_iptm" in conf else None,
            "complex_pLDDT": round(float(conf["complex_plddt"]), 4) if "complex_plddt" in conf else None,
            "confidence_score": round(float(conf["confidence_score"]), 4) if "confidence_score" in conf else None,
            "affinity_pred_logIC50_uM": round(float(aff["affinity_pred_value"]), 4) if "affinity_pred_value" in aff else None,
            "binder_probability": round(float(aff["affinity_probability_binary"]), 4) if "affinity_probability_binary" in aff else None,
            "raw_confidence": conf,
            "raw_affinity": aff,
        }
        rows.append(row)

    rows_sorted = sorted(
        rows,
        key=lambda r: (r["binder_probability"] is not None, r["binder_probability"] or -1.0),
        reverse=True,
    )
    print("\n=== Boltz-2 Level-3B Results ===", flush=True)
    print(
        f"{'candidate':<18} {'ipTM':>7} {'lig_ipTM':>9} {'pLDDT':>7} {'conf':>7} {'logIC50_uM':>11} {'p_bind':>7}",
        flush=True,
    )
    for r in rows_sorted:
        print(
            f"{r['candidate']:<18} {str(r['ipTM']):>7} {str(r['ligand_ipTM']):>9} {str(r['complex_pLDDT']):>7} "
            f"{str(r['confidence_score']):>7} {str(r['affinity_pred_logIC50_uM']):>11} {str(r['binder_probability']):>7}",
            flush=True,
        )

    out_json = Path("/content/boltz2_level3b_results.json")
    out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json}", flush=True)


if __name__ == "__main__":
    main()

"""Resume Boltz-2 Repurposing Wave 2 affinity prediction with minimal RAM on an already-folded Colab T4 runtime."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from colab_run_boltz2_repurposing_wave2 import CANDIDATES  # noqa: E402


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
    single_in = Path("/content/boltz_rep_w2_single_in")
    single_out = Path("/content/boltz_rep_w2_single_out")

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

        # Seed existing structure + msa into single_out so boltz skips structure diffusion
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
                for af in new_pred.glob("affinity_*.json"):
                    shutil.copy2(af, src_pred / af.name)


def main() -> None:
    in_dir = Path("/content/boltz_rep_w2_in")
    out_dir = Path("/content/boltz_rep_w2_out")
    boltz_bin = Path("/content/boltz_venv/bin/boltz")
    if not boltz_bin.exists():
        boltz_bin = Path(shutil.which("boltz") or "boltz")

    if not out_dir.exists():
        raise FileNotFoundError(f"Expected existing folded output dir {out_dir}")

    conf_pre = list(out_dir.rglob("confidence_*.json"))
    aff_pre = list(out_dir.rglob("affinity_*.json"))
    print(f"Found on disk: {len(conf_pre)} confidence JSONs, {len(aff_pre)} affinity JSONs", flush=True)

    ok = _try_boltz_low_ram(boltz_bin, in_dir, out_dir)
    if not ok:
        print("Low-RAM full pass was killed or skipped; falling back to 1-by-1 affinity mode...", flush=True)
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
    compact_json = Path("/content/boltz2_repurposing_wave2_compact.json")
    compact_json.write_text(json.dumps(compact_sorted, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json} and {compact_json}", flush=True)
    print("=== JSON_START ===", flush=True)
    print(json.dumps(compact_sorted, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


if __name__ == "__main__":
    main()

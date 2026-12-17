"""Multi-AI 3D consensus validator (GNINA v1.3.3 CNN + Chai-1 independent co-folding) for the 3 finalists + 2 nM controls."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUT = "/content/finalists_multi_ai_consensus.json"
GNINA_URL = "https://github.com/gnina/gnina/releases/download/v1.3.3/gnina.cuda12.8.static"
GNINA_BIN = Path("/content/gnina")
CHAI_VENV = Path("/content/chai_venv")

AA3_TO_1: dict[str, str] = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
    "MSE": "M", "HID": "H", "HIE": "H", "HIP": "H", "CYX": "C",
    "ASH": "D", "GLH": "E",
}

NAD_SMILES = "NC(=O)c1ccc[n+]([C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@@H](n4cnc5c(N)ncnc54)[C@H](O)[C@@H]3O)[C@@H](O)[C@H]2O)c1"

# (key, target_id, pdb_id, label, role, smiles)
COMPLEXES: list[tuple[str, str, str, str, str, str]] = [
    ("CTRL_15pgdh_SW033291", "15pgdh", "9PFL", "SW033291", "Control (1.5 nM)", "CCCCS(=O)C1=C(C2=C(S1)N=C(C=C2C3=CC=CC=C3)C4=CC=CS4)N"),
    ("15pgdh_BROAD_02565", "15pgdh", "9PFL", "losmapimod", "Finalist #1 (Phase 3)", "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1"),
    ("CTRL_ephx2_TPPU", "ephx2", "8S77", "TPPU", "Control (~1-3 nM)", "CCC(=O)N1CCC(NC(=O)Nc2ccc(OC(F)(F)F)cc2)CC1"),
    ("ephx2_BROAD_02802", "ephx2", "8S77", "MK-0557", "Finalist #2 (Phase 3)", "O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21"),
    ("ephx2_CHEMBL2107826", "ephx2", "8S77", "VIBEGRON", "Finalist #3 (Launched)", "O=C(Nc1ccc(C[C@@H]2CC[C@H]([C@H](O)c3ccccc3)N2)cc1)[C@@H]1CCc2nccc(=O)n21"),
]


def _run_capture(cmd: list[str], cwd: Path | None = None, extra_env: dict[str, str] | None = None) -> tuple[int, str]:
    print(f"+ {' '.join(cmd)}", flush=True)
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    if extra_env:
        env.update(extra_env)
    proc = subprocess.Popen(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    assert proc.stdout is not None
    lines: list[str] = []
    for line in proc.stdout:
        print(line, end="", flush=True)
        lines.append(line)
    rc = proc.wait()
    return rc, "".join(lines)


def _extract_pdb_sequence(pdb_path: Path) -> str:
    seq: list[str] = []
    seen_res: set[tuple[str, str, str]] = set()
    for line in pdb_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("ATOM  ") or line[12:16].strip() != "CA":
            continue
        resname = line[17:20].strip().upper()
        if resname not in AA3_TO_1:
            continue
        key = (line[21:22], line[22:26].strip(), line[26:27].strip())
        if key in seen_res:
            continue
        seen_res.add(key)
        seq.append(AA3_TO_1[resname])
    return "".join(seq)


def _get_box(tid: str, pdb_id: str) -> dict[str, float]:
    tmeta = json.loads((ROOT_DIR / "targets" / tid / "target.json").read_text(encoding="utf-8"))
    for conf in tmeta.get("conformations") or []:
        if str(conf.get("pdb_id") or "").upper() == pdb_id.upper():
            return {k: float(v) for k, v in conf["box"].items()}
    raise KeyError(f"Box for {tid} {pdb_id} not found")


def _dry_run() -> None:
    from rdkit import Chem

    for key, tid, pdb_id, label, role, smi in COMPLEXES:
        mol = Chem.MolFromSmiles(smi)
        assert mol is not None, f"Invalid SMILES for {key}: {smi}"
        rec = ROOT_DIR / "targets" / tid / f"{pdb_id}_receptor.pdb"
        assert rec.exists(), f"Missing receptor {rec}"
        seq = _extract_pdb_sequence(rec)
        assert len(seq) > 100, f"Too short seq for {rec}: {len(seq)}"
        box = _get_box(tid, pdb_id)
        pose_exists = (ROOT_DIR / "docs" / "poses" / f"{key}.pdbqt").exists()
        print(
            f"Dry-run OK: {key:24s} ({label}, {role}) | target={tid}/{pdb_id} len={len(seq)} aa "
            f"| atoms={mol.GetNumAtoms()} | box=({box['center_x']:.2f},{box['center_y']:.2f},{box['center_z']:.2f}) "
            f"| existing_pose={pose_exists}"
        )


def _ensure_rdkit() -> None:
    try:
        import rdkit  # noqa: F401
    except ImportError:
        rc, _ = _run_capture([sys.executable, "-m", "pip", "install", "-q", "rdkit", "numpy", "requests"])
        if rc != 0:
            raise RuntimeError("Failed to install rdkit")


def _collect_nvidia_lib_paths() -> list[str]:
    dirs: list[str] = []
    for root in (
        Path("/content/gnina_cu12"),
        Path("/content/chai_venv"),
        Path("/usr/local"),
        Path("/usr/lib/x86_64-linux-gnu"),
    ):
        if not root.exists():
            continue
        if root.name == "x86_64-linux-gnu":
            dirs.append(str(root))
            continue
        for pat in ("**/nvidia/*/lib", "**/cuda*/lib64", "**/cuda*/targets/x86_64-linux/lib"):
            for p in root.glob(pat):
                if p.is_dir() and str(p) not in dirs:
                    dirs.append(str(p))
    return dirs


def _ensure_gnina() -> tuple[Path, dict[str, str]]:
    if not GNINA_BIN.exists() or GNINA_BIN.stat().st_size < 10_000_000:
        rc, _ = _run_capture(["curl", "-fsSL", "-L", "-o", str(GNINA_BIN), GNINA_URL])
        if rc != 0:
            raise RuntimeError("Failed to download GNINA static binary")
    mode = GNINA_BIN.stat().st_mode
    GNINA_BIN.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    cu12_dir = Path("/content/gnina_cu12")
    if not any(cu12_dir.glob("**/libcudart.so.12*")):
        uv_bin = shutil.which("uv")
        pkgs = [
            "nvidia-cuda-runtime-cu12",
            "nvidia-cublas-cu12",
            "nvidia-curand-cu12",
            "nvidia-cudnn-cu12",
            "nvidia-cusparse-cu12",
            "nvidia-nvjitlink-cu12",
        ]
        if uv_bin:
            _run_capture([uv_bin, "pip", "install", "-q", "--target", str(cu12_dir), "--python", sys.executable, *pkgs])
        else:
            _run_capture([sys.executable, "-m", "pip", "install", "-q", "--target", str(cu12_dir), *pkgs])

    lib_dirs = _collect_nvidia_lib_paths()
    existing_ld = os.environ.get("LD_LIBRARY_PATH", "")
    ld_path = ":".join([*lib_dirs, *([existing_ld] if existing_ld else [])])
    gnina_env = {"LD_LIBRARY_PATH": ld_path}

    rc_help, help_txt = _run_capture([str(GNINA_BIN), "--version"], extra_env=gnina_env)
    if rc_help != 0:
        _run_capture(["bash", "-c", f"LD_LIBRARY_PATH='{ld_path}' ldd '{GNINA_BIN}' | grep 'not found' || true"])
        print(f"[warn] gnina --version returned {rc_help}: {help_txt[-300:]}", flush=True)
    return GNINA_BIN, gnina_env


def _smiles_to_3d_sdf(smiles: str, sdf_path: Path) -> None:
    from rdkit import Chem
    from rdkit.Chem import AllChem

    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = 42
    rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        AllChem.EmbedMolecule(mol, AllChem.ETKDGv2())
    AllChem.MMFFOptimizeMolecule(mol, maxIters=500)
    writer = Chem.SDWriter(str(sdf_path))
    writer.write(mol)
    writer.close()


def _pdbqt_to_sdf(smiles: str, pdbqt_path: Path, sdf_path: Path) -> bool:
    sys.path.insert(0, str(ROOT_DIR / "tools"))
    from rdkit import Chem
    from gpu_md_validate import _pdbqt_to_rdkit_3d

    mol_h = _pdbqt_to_rdkit_3d(smiles, pdbqt_path.read_text(encoding="utf-8"))
    writer = Chem.SDWriter(str(sdf_path))
    writer.write(mol_h)
    writer.close()
    return True


def _parse_sdf_gnina_props(sdf_path: Path) -> list[dict[str, float]]:
    from rdkit import Chem

    suppl = Chem.SDMolSupplier(str(sdf_path), removeHs=False)
    modes: list[dict[str, float]] = []
    for mol in suppl:
        if mol is None:
            continue
        props = mol.GetPropsAsDict()
        rec: dict[str, float] = {}
        for k_in, k_out in [
            ("minimizedAffinity", "minimized_affinity_kcal"),
            ("CNNscore", "cnn_score"),
            ("CNNaffinity", "cnn_affinity_pk"),
            ("CNN_VS", "cnn_vs"),
        ]:
            if k_in in props:
                try:
                    rec[k_out] = round(float(props[k_in]), 4)
                except Exception:
                    pass
        if "cnn_affinity_pk" in rec:
            rec["cnn_ic50_uM"] = round(10.0 ** (6.0 - rec["cnn_affinity_pk"]), 4)
        if rec:
            modes.append(rec)
    return modes


def _parse_gnina_score_stdout(txt: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for pat, key in [
        (r"Affinity:\s*([-+]?\d+\.\d+)", "minimized_affinity_kcal"),
        (r"CNNscore:\s*([-+]?\d+\.\d+)", "cnn_score"),
        (r"CNNaffinity:\s*([-+]?\d+\.\d+)", "cnn_affinity_pk"),
    ]:
        m = re.search(pat, txt)
        if m:
            out[key] = round(float(m.group(1)), 4)
    if "cnn_affinity_pk" in out:
        out["cnn_ic50_uM"] = round(10.0 ** (6.0 - out["cnn_affinity_pk"]), 4)
    return out


def _run_gnina_stage(work_dir: Path) -> dict[str, Any]:
    gnina, gnina_env = _ensure_gnina()
    gnina_dir = work_dir / "gnina"
    gnina_dir.mkdir(parents=True, exist_ok=True)
    out: dict[str, Any] = {}

    for key, tid, pdb_id, label, role, smi in COMPLEXES:
        rec_pdb = ROOT_DIR / "targets" / tid / f"{pdb_id}_receptor.pdb"
        box = _get_box(tid, pdb_id)
        lig_in = gnina_dir / f"{key}_init.sdf"
        lig_out = gnina_dir / f"{key}_docked.sdf"
        _smiles_to_3d_sdf(smi, lig_in)

        cmd = [
            str(gnina),
            "-r", str(rec_pdb),
            "-l", str(lig_in),
            "-o", str(lig_out),
            "--center_x", f"{box['center_x']:.3f}",
            "--center_y", f"{box['center_y']:.3f}",
            "--center_z", f"{box['center_z']:.3f}",
            "--size_x", f"{box['size_x']:.1f}",
            "--size_y", f"{box['size_y']:.1f}",
            "--size_z", f"{box['size_z']:.1f}",
            "--exhaustiveness", "16",
            "--num_modes", "5",
            "--cnn_scoring", "rescore",
            "--seed", "42",
        ]
        rc, log = _run_capture(cmd, extra_env=gnina_env)
        if rc != 0 or not lig_out.exists():
            out[key] = {"error": f"gnina rc={rc}", "log_tail": log[-400:]}
            continue

        modes = _parse_sdf_gnina_props(lig_out)
        best_by_cnn = max(modes, key=lambda m: m.get("cnn_score", 0.0)) if modes else {}
        best_by_vina = modes[0] if modes else {}

        pose_score: dict[str, float] | None = None
        pose_pdbqt = ROOT_DIR / "docs" / "poses" / f"{key}.pdbqt"
        if pose_pdbqt.exists():
            vina_sdf = gnina_dir / f"{key}_vina_pose.sdf"
            try:
                _pdbqt_to_sdf(smi, pose_pdbqt, vina_sdf)
                rc_s, txt_s = _run_capture([str(gnina), "-r", str(rec_pdb), "-l", str(vina_sdf), "--score_only"], extra_env=gnina_env)
                if rc_s == 0:
                    pose_score = _parse_gnina_score_stdout(txt_s)
            except Exception as exc:
                pose_score = {"error": str(exc)}

        out[key] = {
            "dock_top_vina": best_by_vina,
            "dock_best_cnn": best_by_cnn,
            "n_modes": len(modes),
            "existing_vina_pose_score": pose_score,
        }
    return out


def _run_chai_stage(work_dir: Path) -> dict[str, Any]:
    """Run independent Chai-1 co-folding (ESM embeddings, zero MSA dependency) in an isolated venv."""
    chai_dir = work_dir / "chai1"
    chai_dir.mkdir(parents=True, exist_ok=True)
    chai_py = CHAI_VENV / "bin" / "python"

    try:
        if not chai_py.exists():
            uv_bin = shutil.which("uv")
            py_bin = shutil.which("python3.12") or sys.executable
            if uv_bin:
                rc, log = _run_capture([uv_bin, "venv", "--python", py_bin, str(CHAI_VENV)])
                if rc != 0:
                    return {"status": "error", "error": f"uv venv failed: {log[-300:]}"}
                rc, log = _run_capture([uv_bin, "pip", "install", "-q", "--python", str(chai_py), "chai_lab"])
            else:
                rc, log = _run_capture([sys.executable, "-m", "pip", "install", "-q", "chai_lab"])
                chai_py = Path(sys.executable)
            if rc != 0:
                return {"status": "error", "error": f"chai_lab install failed: {log[-500:]}"}
    except Exception as exc:
        return {"status": "error", "error": str(exc)}

    runner_code = """
import os
os.environ["MPLBACKEND"] = "Agg"
import json, sys, numpy as np
from pathlib import Path
from chai_lab.chai1 import run_inference

fasta_path = Path(sys.argv[1])
out_dir = Path(sys.argv[2])
out_dir.mkdir(parents=True, exist_ok=True)
candidates = run_inference(
    fasta_file=fasta_path,
    output_dir=out_dir,
    num_trunk_recycles=3,
    num_diffn_timesteps=200,
    num_diffn_samples=1,
    seed=42,
    device="cuda:0",
    use_esm_embeddings=True,
)
scores = []
for p in sorted(out_dir.glob("scores.model_idx_*.npz")):
    d = np.load(p, allow_pickle=True)
    rec = {"file": p.name}
    for k in ("aggregate_score", "ptm", "iptm", "per_chain_pair_iptm", "has_inter_chain_clashes"):
        if k in d:
            v = d[k]
            rec[k] = v.tolist() if hasattr(v, "tolist") else v
    scores.append(rec)
print("CHAI_RESULT_JSON:" + json.dumps(scores))
"""
    runner_py = chai_dir / "run_one.py"
    runner_py.write_text(runner_code, encoding="utf-8")

    results: dict[str, Any] = {"status": "ok", "complexes": {}}
    for key, tid, pdb_id, label, role, smi in COMPLEXES:
        seq = _extract_pdb_sequence(ROOT_DIR / "targets" / tid / f"{pdb_id}_receptor.pdb")
        fasta = chai_dir / f"{key}.fasta"
        lines = [f">protein|name={tid}_{pdb_id}", seq, f">ligand|name={key}", smi]
        if tid == "15pgdh":
            lines.extend([">ligand|name=NAD_cofactor", NAD_SMILES])
        fasta.write_text("\n".join(lines) + "\n", encoding="utf-8")

        comp_out = chai_dir / f"out_{key}"
        if comp_out.exists():
            shutil.rmtree(comp_out)
        rc, log = _run_capture([str(chai_py), str(runner_py), str(fasta), str(comp_out)])
        if rc != 0:
            results["complexes"][key] = {"error": f"chai rc={rc}", "log_tail": log[-400:]}
            continue
        m = re.search(r"CHAI_RESULT_JSON:(\[.*\])", log)
        if not m:
            results["complexes"][key] = {"error": "Missing CHAI_RESULT_JSON in stdout", "log_tail": log[-400:]}
            continue
        scores = json.loads(m.group(1))
        top = max(scores, key=lambda x: float(x.get("aggregate_score", [0])[0] if isinstance(x.get("aggregate_score"), list) else x.get("aggregate_score", 0))) if scores else {}
        results["complexes"][key] = {"top": top, "all_models": scores}
    return results


def _scalar(val: Any) -> float | None:
    if isinstance(val, list):
        return _scalar(val[0]) if val else None
    if isinstance(val, (int, float)) and math.isfinite(val):
        return round(float(val), 4)
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Run GNINA v1.3.3 CNN + Chai-1 Multi-AI consensus.")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output JSON path.")
    parser.add_argument("--dry-run", action="store_true", help="Validate inputs locally.")
    parser.add_argument("--skip-chai", action="store_true", help="Run GNINA only.")
    args = parser.parse_args()

    if args.dry_run:
        _dry_run()
        return

    _run_capture(["nvidia-smi"])
    _ensure_rdkit()

    work_dir = Path("/content/multi_ai_work")
    work_dir.mkdir(parents=True, exist_ok=True)

    print("\n=== STAGE A: GNINA v1.3.3 CNN 3D Docking & Pose Rescoring ===", flush=True)
    gnina_res = _run_gnina_stage(work_dir)

    if args.skip_chai:
        chai_res: dict[str, Any] = {"status": "skipped"}
    else:
        print("\n=== STAGE B: Chai-1 Independent Co-Folding (ESM embeddings) ===", flush=True)
        chai_res = _run_chai_stage(work_dir)

    summary_rows: list[dict[str, Any]] = []
    for key, tid, pdb_id, label, role, smi in COMPLEXES:
        g = gnina_res.get(key) or {}
        g_best = g.get("dock_best_cnn") or g.get("dock_top_vina") or {}
        g_pose = g.get("existing_vina_pose_score") or {}
        c_entry = (chai_res.get("complexes") or {}).get(key) or {}
        c_top = c_entry.get("top") or {}
        summary_rows.append({
            "key": key,
            "target_id": tid,
            "pdb_id": pdb_id,
            "label": label,
            "role": role,
            "gnina_dock_cnn_score": g_best.get("cnn_score"),
            "gnina_dock_cnn_pk": g_best.get("cnn_affinity_pk"),
            "gnina_dock_ic50_uM": g_best.get("cnn_ic50_uM"),
            "gnina_dock_vina_kcal": g_best.get("minimized_affinity_kcal"),
            "gnina_vina_pose_cnn_score": g_pose.get("cnn_score") if isinstance(g_pose, dict) else None,
            "gnina_vina_pose_ic50_uM": g_pose.get("cnn_ic50_uM") if isinstance(g_pose, dict) else None,
            "chai1_aggregate": _scalar(c_top.get("aggregate_score")),
            "chai1_iptm": _scalar(c_top.get("iptm")),
            "chai1_ptm": _scalar(c_top.get("ptm")),
            "chai1_pair_iptm": c_top.get("per_chain_pair_iptm"),
            "chai1_error": c_entry.get("error"),
        })

    payload = {
        "summary": summary_rows,
        "gnina": gnina_res,
        "chai1": chai_res,
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("\n=== Multi-AI Consensus Summary ===", flush=True)
    print(f"{'key':24s} {'label':12s} {'CNN_score':9s} {'CNN_IC50_uM':11s} {'Pose_CNN':8s} {'Chai_agg':8s} {'Chai_ipTM':9s}", flush=True)
    for r in summary_rows:
        print(
            f"{r['key']:24s} {r['label']:12s} "
            f"{str(r.get('gnina_dock_cnn_score')):>9s} "
            f"{str(r.get('gnina_dock_ic50_uM')):>11s} "
            f"{str(r.get('gnina_vina_pose_cnn_score')):>8s} "
            f"{str(r.get('chai1_aggregate')):>8s} "
            f"{str(r.get('chai1_iptm')):>9s}",
            flush=True,
        )
    print("=== JSON_START ===", flush=True)
    print(json.dumps(payload, indent=2), flush=True)
    print("=== JSON_END ===", flush=True)


if __name__ == "__main__":
    main()

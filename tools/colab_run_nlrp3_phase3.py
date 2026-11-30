"""Phase-3 NLRP3 verification on Google Colab GPU: Level-3B Boltz-2 + Level-3C 5 ns Explicit-Water MD (with ADP)."""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

# Canonical human NLRP3 NACHT domain (UniProt Q96P20, residues 134..676, 543 aa)
NLRP3_NACHT_SEQ = (
    "KDYRKKYRKYVRSRFQCIEDRNARLGESVSLNKRYTRLRLIKEHRSQQEREQELLAIGKTKTCESPVSPIKMELLFDPDDEHSEPVHTVVFQGAAGIGKTI"
    "LARKMMLDWASGTLYQDRFDYLFYIHCREVSLVTQRSLGDLIMSCCPDPNPPIHKIVRKPSRILFLMDGFDELQGAFDEHIGPLCTDWQKAERGDILLSSLI"
    "RKKLLPEASLLITTRPVALEKLQHLLDHPRHVEILGFSEAKRKEYFFKYFSDEAQARAAFSLIQENEVLFTMCFIPLVCWIVCTGLKQQMESGKSLAQTSKT"
    "TTAVYVFFLSSLLQPRGGSQEHGLCAHLWGLCSLAADGIWNQKILFEESDLRNHGLQKADVSAFLRMNLFQKEVDCEKFYSFIHMTFQEFFAAMYYLLEEEK"
    "EGRTNVPGSRLKLPSRDVTVLLENYGKFEKGYLIFVVRFLFGLVNQERTSYLEKKLSCKISQQIRLELLKWIEVKAKAKKLQIQPSQLELFYCLYEMQEEDF"
    "VQRAMDYFPKIEINLSTRMDHMVSSFCIENCHRV"
)

# 1-based positions within NLRP3_NACHT_SEQ (offset = residue_num - 134 + 1)
POCKET_ANCHOR_RESIDUES = {
    "ALA228": 95,
    "PRO352": 219,
    "THR439": 306,
    "TYR443": 310,
    "ARG578": 445,
}

BOLTZ2_CANDIDATES = {
    "MCC950_neutral": "CC(C)(O)c1coc(S(=O)(=O)NC(=O)Nc2c3c(cc4c2CCC4)CCC3)c1",
    "MCC950_anion_pH74": "CC(C)(O)c1coc(S(=O)(=O)[N-]C(=O)Nc2c3c(cc4c2CCC4)CCC3)c1",
    "PYM50028": "C[C@H]1CC[C@@]2(OC1)O[C@H]1C[C@H]3[C@@H]4CC[C@@H]5C[C@@H](O)CC[C@]5(C)[C@H]4CC[C@]3(C)[C@H]1[C@@H]2C",
    "CHEMBL125343": "CC1(C)C2CC[C@@]1(CS(=O)(=O)N1CCC3(C=C(c4ccccc4)c4ccccc43)CC1)C(=O)C2",
    "larotrectinib": "O=C(Nc1cnn2ccc(N3CCC[C@@H]3c3cc(F)ccc3F)nc12)N1CC[C@H](O)C1",
    "alectinib": "CCc1cc2c(cc1N1CCC(N3CCOCC3)CC1)C(C)(C)c1[nH]c3cc(C#N)ccc3c1C2=O",
}

MD5NS_CANDIDATES = [
    ("MCC950", "MCC950", BOLTZ2_CANDIDATES["MCC950_neutral"]),
    ("BROAD_03637", "PYM50028", BOLTZ2_CANDIDATES["PYM50028"]),
    ("CHEMBL125343", "CHEMBL125343", BOLTZ2_CANDIDATES["CHEMBL125343"]),
    ("BROAD_02457", "larotrectinib", BOLTZ2_CANDIDATES["larotrectinib"]),
    ("BROAD_00257", "alectinib", BOLTZ2_CANDIDATES["alectinib"]),
]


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


def _measure_pocket_distances(cif_path: Path) -> dict[str, float | None]:
    """Measure minimum heavy-atom distances (A) from ligand chain C to anchor NLRP3 residues & ADP."""
    out: dict[str, float | None] = {k: None for k in (*POCKET_ANCHOR_RESIDUES.keys(), "ADP")}
    try:
        import gemmi
    except ImportError:
        return out

    st = gemmi.read_structure(str(cif_path))
    model = st[0]
    if "C" not in model:
        return out
    lig_pts = [
        (at.pos.x, at.pos.y, at.pos.z)
        for res in model["C"]
        for at in res
        if not at.is_hydrogen()
    ]
    if not lig_pts:
        return out

    def _min_dist(pts: list[tuple[float, float, float]]) -> float | None:
        if not pts:
            return None
        best = float("inf")
        for x1, y1, z1 in lig_pts:
            for x2, y2, z2 in pts:
                d2 = (x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2
                if d2 < best:
                    best = d2
        return round(math.sqrt(best), 2) if best < float("inf") else None

    if "A" in model:
        by_seq = {res.seqid.num: res for res in model["A"]}
        for label, seq_idx in POCKET_ANCHOR_RESIDUES.items():
            res = by_seq.get(seq_idx)
            if res is not None:
                pts = [(at.pos.x, at.pos.y, at.pos.z) for at in res if not at.is_hydrogen()]
                out[label] = _min_dist(pts)

    if "B" in model:
        adp_pts = [
            (at.pos.x, at.pos.y, at.pos.z)
            for res in model["B"]
            for at in res
            if not at.is_hydrogen()
        ]
        out["ADP"] = _min_dist(adp_pts)
    return out


def run_boltz2_stage(out_root: Path) -> Path:
    """Prepare YAMLs (NLRP3 134-676 + ADP + ligand), run Boltz-2, and summarize with pocket distances."""
    boltz_bin = Path("/content/boltz_venv/bin/boltz")
    if not boltz_bin.exists():
        found = shutil.which("boltz")
        if found:
            boltz_bin = Path(found)
        else:
            uv_bin = shutil.which("uv")
            py312 = shutil.which("python3.12")
            if uv_bin and py312:
                _run([uv_bin, "venv", "--python", py312, "/content/boltz_venv"])
                _run([uv_bin, "pip", "install", "--python", "/content/boltz_venv/bin/python", "boltz", "pyyaml", "gemmi"])
            else:
                _run([sys.executable, "-m", "pip", "install", "-q", "boltz", "pyyaml", "gemmi"])
                boltz_bin = Path(shutil.which("boltz") or "boltz")

    try:
        import yaml

        def _dump_yaml(d: dict) -> str:
            return yaml.safe_dump(d, sort_keys=False)
    except ImportError:

        def _dump_yaml(d: dict) -> str:
            return json.dumps(d, indent=2)

    in_dir = out_root / "boltz_inputs"
    boltz_out = out_root / "boltz_out"
    in_dir.mkdir(parents=True, exist_ok=True)
    boltz_out.mkdir(parents=True, exist_ok=True)

    for name, smi in BOLTZ2_CANDIDATES.items():
        spec = {
            "version": 1,
            "sequences": [
                {"protein": {"id": "A", "sequence": NLRP3_NACHT_SEQ}},
                {"ligand": {"id": "B", "ccd": "ADP"}},
                {"ligand": {"id": "C", "smiles": smi}},
            ],
            "properties": [{"affinity": {"binder": "C"}}],
        }
        (in_dir / f"{name}.yaml").write_text(_dump_yaml(spec), encoding="utf-8")

    try:
        import gemmi  # noqa: F401
    except ImportError:
        _run([sys.executable, "-m", "pip", "install", "-q", "gemmi"])

    _run([
        str(boltz_bin),
        "predict",
        str(in_dir),
        "--out_dir",
        str(boltz_out),
        "--use_msa_server",
        "--recycling_steps",
        "3",
        "--diffusion_samples",
        "1",
        "--no_kernels",
    ])

    rows = []
    for name in BOLTZ2_CANDIDATES:
        conf_files = sorted(boltz_out.rglob(f"confidence_{name}_*.json"))
        aff_files = sorted(boltz_out.rglob(f"affinity_{name}*.json"))
        cif_files = sorted(boltz_out.rglob(f"{name}_model_*.cif"))
        conf = json.loads(conf_files[0].read_text(encoding="utf-8")) if conf_files else {}
        aff = json.loads(aff_files[0].read_text(encoding="utf-8")) if aff_files else {}
        dists = _measure_pocket_distances(cif_files[0]) if cif_files else {}
        rows.append({
            "candidate": name,
            "ipTM": round(float(conf["iptm"]), 4) if "iptm" in conf else None,
            "ligand_ipTM": round(float(conf["ligand_iptm"]), 4) if "ligand_iptm" in conf else None,
            "complex_pLDDT": round(float(conf["complex_plddt"]), 4) if "complex_plddt" in conf else None,
            "confidence_score": round(float(conf["confidence_score"]), 4) if "confidence_score" in conf else None,
            "affinity_pred_logIC50_uM": round(float(aff["affinity_pred_value"]), 4) if "affinity_pred_value" in aff else None,
            "binder_probability": round(float(aff["affinity_probability_binary"]), 4) if "affinity_probability_binary" in aff else None,
            "pocket_distances_A": dists,
            "cif_path": str(cif_files[0]) if cif_files else None,
            "raw_confidence": conf,
            "raw_affinity": aff,
        })

    rows.sort(
        key=lambda r: (r["binder_probability"] is not None, r["binder_probability"] or -1.0),
        reverse=True,
    )
    print("\n=== NLRP3 Phase-3 Boltz-2 Level-3B Results ===", flush=True)
    print(f"{'candidate':<20} {'ipTM':>7} {'lig_ipTM':>9} {'pLDDT':>7} {'p_bind':>7} {'ARG578(A)':>10} {'ALA228(A)':>10}", flush=True)
    for r in rows:
        d = r.get("pocket_distances_A") or {}
        print(
            f"{r['candidate']:<20} {str(r['ipTM']):>7} {str(r['ligand_ipTM']):>9} "
            f"{str(r['complex_pLDDT']):>7} {str(r['binder_probability']):>7} "
            f"{str(d.get('ARG578')):>10} {str(d.get('ALA228')):>10}",
            flush=True,
        )

    out_json = out_root / "nlrp3_boltz2_level3b_results.json"
    out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"\nSaved {out_json}", flush=True)
    return out_json


def run_md5ns_stage(out_root: Path, ns: float = 5.0) -> Path:
    """Run Level-3C 5 ns explicit-water MD (TIP3P + PME + 150 mM NaCl + retained ADP) on NLRP3."""
    md_dir = out_root / "nlrp3_md5ns_results"
    md_dir.mkdir(parents=True, exist_ok=True)
    script = ROOT_DIR / "tools" / "gpu_md_explicit_water.py"
    summary = []

    for mol_id, name, smi in MD5NS_CANDIDATES:
        out_file = md_dir / f"md_explicit_nlrp3_{mol_id}.json"
        cmd = [
            sys.executable,
            str(script),
            "--target", "nlrp3",
            "--mol-id", mol_id,
            "--name", name,
            "--smiles", smi,
            "--ns", str(ns),
            "--keep-cofactors",
            "--out", str(out_file),
        ]
        _run(cmd)
        if out_file.exists():
            summary.append(json.loads(out_file.read_text(encoding="utf-8")))

    summary_path = out_root / "nlrp3_md5ns_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\nSaved {summary_path}", flush=True)
    return summary_path


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAgingLab NLRP3 Phase-3 Colab Runner (Boltz-2 + 5 ns Explicit Water + ADP).")
    parser.add_argument("--stage", default="boltz2", choices=["boltz2", "md5ns", "all"])
    parser.add_argument("--out-dir", default="/content/nlrp3_phase3_out")
    parser.add_argument("--ns", type=float, default=5.0)
    args = parser.parse_args()

    out_root = Path(args.out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    _run(["nvidia-smi"])

    if args.stage in ("boltz2", "all"):
        run_boltz2_stage(out_root)
    if args.stage in ("md5ns", "all"):
        run_md5ns_stage(out_root, ns=args.ns)


if __name__ == "__main__":
    main()

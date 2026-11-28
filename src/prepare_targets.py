"""Prepare 3D receptor conformations, native boxes, self-redocking checks, and ChEMBL actives."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import gemmi
import numpy as np
import requests
from rdkit import Chem

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from dock_core import morgan_fp, prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock, standardize_and_profile

TARGETS_DIR = ROOT_DIR / "targets"
RAW_DIR = ROOT_DIR / "data" / "raw"
VINA_EXE = resolve_vina_exe(ROOT_DIR)
CHEMBL_CLI = Path(
    os.environ.get(
        "OAD_CHEMBL_CLI",
        str(Path.home() / ".gemini" / "config" / "plugins" / "chemistry" / "skills" / "chembl_database" / "scripts" / "chembl_api.py"),
    )
)
UV_EXE = Path(os.environ.get("USERPROFILE", str(Path.home()))) / ".local" / "bin" / ("uv.exe" if os.name == "nt" else "uv")

TARGET_SPECS = {
    "15pgdh": {
        "name": "15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)",
        "gene": "HPGD",
        "uniprot": "P15428",
        "chembl_target_id": "CHEMBL1293255",
        "aging_rationale": (
            "15-PGDH degrades PGE2; inhibiting 15-PGDH restores tissue prostaglandin E2 levels, "
            "rejuvenates aged skeletal muscle mass/strength, and promotes tissue regeneration "
            "(Palla et al., Science 2021)."
        ),
        "box_size": 22.0,
        "conformations": [
            {"pdb_id": "9PFL", "ligand_resname": "A1CH2", "keep_cofactors": ["NAD"], "resolution": 1.65},
            {"pdb_id": "9PFM", "ligand_resname": "SWL", "keep_cofactors": ["NAD"], "resolution": 1.88},
        ],
    },
    "cgas": {
        "name": "Cyclic GMP-AMP synthase (cGAS)",
        "gene": "CGAS",
        "uniprot": "Q8N884",
        "chembl_target_id": "CHEMBL4105728",
        "aging_rationale": (
            "cGAS senses cytosolic chromatin fragments in senescent cells and drives SASP/inflammaging "
            "via cGAS-STING signaling; selective catalytic inhibition suppresses chronic neuroinflammation "
            "and age-related functional decline (Gulen et al., Nature 2023)."
        ),
        "box_size": 22.0,
        "conformations": [
            {"pdb_id": "9ELX", "ligand_resname": "A1BJH", "keep_cofactors": ["ZN", "MN", "ANP", "ATP"], "resolution": 1.53},
            {"pdb_id": "9MDC", "ligand_resname": "A1BJA", "keep_cofactors": ["ZN", "MN", "ANP", "ATP"], "resolution": 1.25},
        ],
    },
    "cd38": {
        "name": "ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (CD38)",
        "gene": "CD38",
        "uniprot": "P28907",
        "chembl_target_id": "CHEMBL4660",
        "aging_rationale": (
            "CD38 is the main NAD+-consuming ectoenzyme whose expression rises sharply in aged tissues, "
            "driving systemic NAD+ decline; inhibiting CD38 restores NAD+ levels and metabolic healthspan "
            "(Camacho-Pereira et al., Cell Metabolism 2016)."
        ),
        "box_size": 22.0,
        "conformations": [
            {"pdb_id": "6VUA", "ligand_resname": "ROJ", "keep_cofactors": [], "resolution": 1.50},
            {"pdb_id": "3ROK", "ligand_resname": "27C", "keep_cofactors": [], "resolution": 1.65},
        ],
    },
}

_AROMATIC_RES_ATOMS = {
    "PHE": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"},
    "TYR": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"},
    "TRP": {"CG", "CD1", "CD2", "CE2", "CE3", "CZ2", "CZ3", "CH2"},
    "HIS": {"CG", "CD2", "CE1"},
    "HID": {"CG", "CD2", "CE1"},
    "HIE": {"CG", "CD2", "CE1"},
    "HIP": {"CG", "CD2", "CE1"},
}


def download_cif(pdb_id: str, dest: Path) -> Path:
    """Download mmCIF coordinate file from RCSB PDB if missing."""
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://files.rcsb.org/download/{pdb_id.upper()}.cif"
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return dest


def _unit_vec(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    return v / n if n > 1e-8 else np.array([1.0, 0.0, 0.0])


def add_polar_hydrogens_pdb(pdb_lines: list[str], ph: float = 7.4) -> list[str]:
    """Add backbone amide and Ser/Thr/Tyr polar hydrogens deterministically."""
    residues = []
    res_map = {}
    for line in pdb_lines:
        if not line.startswith(("ATOM  ", "HETATM")):
            continue
        aname = line[12:16].strip()
        rname = line[17:20].strip().upper()
        chain = line[21:22]
        rseq = line[22:27]
        coord = np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])], dtype=float)
        elem = line[76:78].strip().upper() if len(line) >= 78 else re.sub(r"[^A-Za-z]", "", aname)[:1].upper()
        key = (chain, rseq)
        if key not in res_map:
            rec = {"chain": chain, "rseq": rseq, "rname": rname, "atoms": {}, "lines": []}
            res_map[key] = rec
            residues.append(rec)
        res_map[key]["atoms"][aname] = coord
        res_map[key]["lines"].append((aname, elem, coord, line))

    out: list[str] = []
    serial = 0

    def fmt_h(ser: int, aname: str, rname: str, ch: str, rseq: str, xyz: np.ndarray) -> str:
        return (
            f"ATOM  {ser:5d}  {aname:<3s} {rname:>3s} {ch:1s}{rseq:5s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}  1.00  0.00           H  \n"
        )

    for idx, res in enumerate(residues):
        rname = res["rname"]
        atoms = res["atoms"]
        ch = res["chain"]
        rseq = res["rseq"]
        assigned = "HIE" if rname == "HIS" and ph >= 6.2 else ("HIP" if rname == "HIS" else rname)
        has_h = any(el == "H" for _, el, _, _ in res["lines"])

        for _, _, _, orig in res["lines"]:
            serial += 1
            upd = f"{orig[:6]}{serial:5d}{orig[11:17]}{assigned:>3s}{orig[20:]}"
            out.append(upd if upd.endswith("\n") else upd + "\n")

        if has_h or not any(l[3].startswith("ATOM  ") for l in res["lines"]):
            continue

        if rname != "PRO" and "N" in atoms and "CA" in atoms and idx > 0 and residues[idx - 1]["chain"] == ch and "C" in residues[idx - 1]["atoms"]:
            v = _unit_vec(_unit_vec(atoms["N"] - atoms["CA"]) + _unit_vec(atoms["N"] - residues[idx - 1]["atoms"]["C"]))
            serial += 1
            out.append(fmt_h(serial, "H", assigned, ch, rseq, atoms["N"] + 1.01 * v))

        if rname == "SER" and "OG" in atoms and "CB" in atoms:
            serial += 1
            out.append(fmt_h(serial, "HG", assigned, ch, rseq, atoms["OG"] + 0.96 * _unit_vec(atoms["OG"] - atoms["CB"])))
        elif rname == "THR" and "OG1" in atoms and "CB" in atoms:
            serial += 1
            out.append(fmt_h(serial, "HG1", assigned, ch, rseq, atoms["OG1"] + 0.96 * _unit_vec(atoms["OG1"] - atoms["CB"])))
        elif rname == "TYR" and "OH" in atoms and "CZ" in atoms:
            serial += 1
            out.append(fmt_h(serial, "HH", assigned, ch, rseq, atoms["OH"] + 0.96 * _unit_vec(atoms["OH"] - atoms["CZ"])))

    out.append("END\n")
    return out


def pdb_lines_to_pdbqt(pdb_lines: list[str], out_pdbqt: Path) -> None:
    """Convert cleaned protonated PDB lines into AutoDock4/Vina rigid receptor PDBQT."""
    heavy = []
    parsed = []
    for line in pdb_lines:
        if not line.startswith(("ATOM  ", "HETATM")):
            continue
        aname = line[12:16].strip()
        rname = line[17:20].strip().upper()
        x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
        elem = line[76:78].strip().upper() if len(line) >= 78 else ""
        if not elem:
            elem = re.sub(r"[^A-Za-z]", "", aname)[:1].upper()
        parsed.append((line, aname, rname, x, y, z, elem))
        if elem != "H":
            heavy.append((np.array([x, y, z], dtype=float), elem))

    out = []
    serial = 0
    for line, aname, rname, x, y, z, elem in parsed:
        if elem == "H":
            pt = np.array([x, y, z], dtype=float)
            nearest = ""
            best_d = 1.35
            for hc, hel in heavy:
                if abs(hc[0] - x) > best_d or abs(hc[1] - y) > best_d or abs(hc[2] - z) > best_d:
                    continue
                d = float(np.linalg.norm(hc - pt))
                if d < best_d:
                    best_d = d
                    nearest = hel
            if nearest in ("N", "O", "S"):
                ad4 = "HD"
            else:
                continue
        elif elem == "C":
            ad4 = "A" if aname in _AROMATIC_RES_ATOMS.get(rname, set()) else "C"
        elif elem == "O":
            ad4 = "OA"
        elif elem == "N":
            ad4 = "NA" if (rname in ("HIS", "HID", "HIE") and aname in ("ND1", "NE2")) else "N"
        elif elem == "S":
            ad4 = "SA"
        elif elem == "P":
            ad4 = "P"
        elif elem in ("F", "CL", "BR", "I", "MG", "ZN", "FE", "CA", "MN"):
            ad4 = elem.capitalize()
        else:
            ad4 = "C"

        serial += 1
        out.append(f"{line[:6]}{serial:5d}{line[11:54]}  1.00  0.00     0.000 {ad4:<2s}\n")
    out_pdbqt.write_text("".join(out), encoding="utf-8")


def prepare_conformation(tid: str, conf: dict, box_size: float) -> dict:
    """Extract protein chain + non-overlapping cofactors, box, and native ligand."""
    pdb_id = conf["pdb_id"]
    lig_resname = conf["ligand_resname"].upper()
    keep_cofactors = {c.upper() for c in conf.get("keep_cofactors", [])}

    t_dir = TARGETS_DIR / tid
    t_dir.mkdir(parents=True, exist_ok=True)
    cif_path = download_cif(pdb_id, RAW_DIR / "pdb" / f"{pdb_id}.cif")

    st = gemmi.read_structure(str(cif_path))
    model = st[0]

    # Find chain containing target co-crystallized ligand
    target_chain = None
    lig_coords = []
    for ch in model:
        for res in ch:
            if res.name.strip().upper() == lig_resname:
                target_chain = ch
                for at in res:
                    if at.element.name != "H" and (at.altloc in ("\x00", " ", "A")):
                        lig_coords.append([at.pos.x, at.pos.y, at.pos.z])
                break
        if target_chain is not None:
            break

    if target_chain is None or not lig_coords:
        raise RuntimeError(f"Ligand {lig_resname} not found in {pdb_id}")

    lig_xyz = np.array(lig_coords, dtype=float)
    centroid = lig_xyz.mean(axis=0)
    box = {
        "center_x": round(float(centroid[0]), 3),
        "center_y": round(float(centroid[1]), 3),
        "center_z": round(float(centroid[2]), 3),
        "size_x": float(box_size),
        "size_y": float(box_size),
        "size_z": float(box_size),
    }

    # Fetch native ligand SMILES from RCSB chem_comp REST API for clean self-redocking check
    comp_resp = requests.get(f"https://data.rcsb.org/rest/v1/core/chemcomp/{lig_resname}", timeout=15).json()
    native_smiles = (
        comp_resp.get("rcsb_chem_comp_descriptor", {}).get("smilesstereo")
        or comp_resp.get("rcsb_chem_comp_descriptor", {}).get("smiles")
        or ""
    )

    # Extract polymer chain + nearby non-overlapping cofactors via minimal gemmi structure
    rec_lines: list[str] = []
    pocket_res_set: set[str] = set()
    kept_cofactors_actual: list[str] = []

    def fmt_atom(record_type: str, ser: int, at: gemmi.Atom, rname: str, ch_name: str, seq_num: int) -> str:
        aname = at.name.strip()
        aname_fmt = f" {aname:<3s}" if len(aname) < 4 else f"{aname:<4s}"
        el = at.element.name.upper()
        return (
            f"{record_type:<6s}{ser:5d} {aname_fmt} {rname:>3s} {ch_name[0]:1s}{seq_num:4d}    "
            f"{at.pos.x:8.3f}{at.pos.y:8.3f}{at.pos.z:8.3f}  1.00{at.b_iso:6.2f}          {el:>2s}  \n"
        )

    ser = 0
    for ch in model:
        is_target_ch = ch.name == target_chain.name
        for res in ch:
            rname = res.name.strip().upper()
            is_poly = res.entity_type == gemmi.EntityType.Polymer
            if is_poly and is_target_ch:
                res_tag = f"{rname}{res.seqid.num}_{ch.name[0]}"
                for at in res:
                    if at.altloc not in ("\x00", " ", "A") or at.element.name == "H":
                        continue
                    pt = np.array([at.pos.x, at.pos.y, at.pos.z], dtype=float)
                    if float(np.linalg.norm(lig_xyz - pt, axis=1).min()) <= 5.0:
                        pocket_res_set.add(res_tag)
                    ser += 1
                    rec_lines.append(fmt_atom("ATOM", ser, at, rname, ch.name, res.seqid.num))
            elif (rname in keep_cofactors) and (res.entity_type == gemmi.EntityType.NonPolymer):
                # Keep cofactor if near target chain binding site (< 10 A from ligand) and non-overlapping (>= 2.1 A)
                cof_pts = [
                    [at.pos.x, at.pos.y, at.pos.z]
                    for at in res
                    if at.altloc in ("\x00", " ", "A") and at.element.name != "H"
                ]
                if not cof_pts:
                    continue
                cof_xyz = np.array(cof_pts, dtype=float)
                dists = np.linalg.norm(cof_xyz[:, None, :] - lig_xyz[None, :, :], axis=2)
                min_d = float(dists.min())
                if 2.1 <= min_d <= 12.0:
                    res_tag = f"{rname}{res.seqid.num}_{ch.name[0]}"
                    kept_cofactors_actual.append(res_tag)
                    if min_d <= 5.0:
                        pocket_res_set.add(res_tag)
                    for at in res:
                        if at.altloc not in ("\x00", " ", "A") or at.element.name == "H":
                            continue
                        ser += 1
                        rec_lines.append(fmt_atom("HETATM", ser, at, rname, ch.name, res.seqid.num))

    protonated_lines = add_polar_hydrogens_pdb(rec_lines, ph=7.4)
    rec_pdb = t_dir / f"{pdb_id}_receptor.pdb"
    rec_pdbqt = t_dir / f"{pdb_id}_receptor.pdbqt"
    rec_pdb.write_text("".join(protonated_lines), encoding="utf-8")
    pdb_lines_to_pdbqt(protonated_lines, rec_pdbqt)

    # Self-redocking sanity check with native inhibitor SMILES
    redock_kcal = None
    if native_smiles:
        mol, _ = standardize_and_profile(native_smiles)
        if mol is not None:
            pdbqt_str, err = prepare_ligand_pdbqt(mol, seed=42)
            if pdbqt_str:
                dk = run_vina_dock(VINA_EXE, rec_pdbqt, pdbqt_str, box, exhaustiveness=8, seed=42, cpu=1)
                if dk["ok"]:
                    redock_kcal = dk["affinity_kcal"]

    print(
        f"  [{tid} {pdb_id}] chain={target_chain.name} lig={lig_resname} "
        f"cofactors={kept_cofactors_actual} pocket_res={len(pocket_res_set)} "
        f"self_redock={redock_kcal} kcal/mol"
    )
    return {
        "pdb_id": pdb_id,
        "resolution": conf["resolution"],
        "ligand_resname": lig_resname,
        "native_smiles": native_smiles,
        "chain": target_chain.name,
        "kept_cofactors": kept_cofactors_actual,
        "receptor_pdb": f"targets/{tid}/{pdb_id}_receptor.pdb",
        "receptor_pdbqt": f"targets/{tid}/{pdb_id}_receptor.pdbqt",
        "box": box,
        "pocket_residues": sorted(pocket_res_set),
        "self_redock_kcal": redock_kcal,
    }


def fetch_chembl_actives(tid: str, chembl_target_id: str) -> list[dict]:
    """Fetch known potent IC50 actives (<= 1000 nM) strictly via chembl_api.py."""
    t_dir = TARGETS_DIR / tid
    out_raw = t_dir / "chembl_activities_raw.json"
    if not out_raw.exists():
        cmd = [
            str(UV_EXE),
            "run",
            str(CHEMBL_CLI),
            "activity",
            "--filter",
            f"target_chembl_id={chembl_target_id}",
            "standard_type=IC50",
            "--normalize",
            "--limit",
            "250",
            "--output",
            str(out_raw),
        ]
        subprocess.run(cmd, check=True)

    raw_data = json.loads(out_raw.read_text(encoding="utf-8"))
    records = raw_data.get("activities", [])
    by_inchi: dict[str, dict] = {}
    for rec in records:
        val_nm = rec.get("normalized_value_nM")
        smi = rec.get("canonical_smiles")
        rel = rec.get("standard_relation") or "="
        if not smi or val_nm is None or rel not in ("=", "<", "<="):
            continue
        if float(val_nm) > 1000.0 or float(val_nm) <= 0.0:
            continue
        mol, prof = standardize_and_profile(smi)
        if mol is None or prof["mw"] > 600:
            continue
        ik = prof["inchi_key"]
        if ik not in by_inchi or float(val_nm) < by_inchi[ik]["ic50_nM"]:
            by_inchi[ik] = {
                "chembl_id": rec.get("molecule_chembl_id"),
                "smiles": prof["canonical_smiles"],
                "inchi_key": ik,
                "ic50_nM": round(float(val_nm), 2),
                "mw": prof["mw"],
                "clogp": prof["clogp"],
                "hbd": prof["hbd"],
                "qed": prof["qed"],
                "fp_bitstring": morgan_fp(mol).ToBitString(),
            }
    actives = sorted(by_inchi.values(), key=lambda x: x["ic50_nM"])
    (t_dir / "known_actives.json").write_text(json.dumps(actives, indent=2), encoding="utf-8")
    print(f"  [{tid}] ChEMBL IC50<=1000nM unique actives={len(actives)}")
    return actives


def write_agent_brief(tid: str, meta: dict) -> None:
    """Write a self-contained lefttosolve-style agent.txt brief for this target."""
    t_dir = TARGETS_DIR / tid
    c0 = meta["conformations"][0]
    lines = [
        f"# OpenAgingDock Target Brief: {tid} ({meta['name']})",
        "",
        f"- **Gene / UniProt / ChEMBL**: `{meta['gene']}` / `{meta['uniprot']}` / `{meta['chembl_target_id']}`",
        f"- **Aging Biology**: {meta['aging_rationale']}",
        f"- **Known ChEMBL IC50<=1000nM actives**: {meta['n_known_actives']}",
        f"- **Conformations ({len(meta['conformations'])})**: "
        + ", ".join(f"{c['pdb_id']} ({c['resolution']} A, self-redock {c['self_redock_kcal']} kcal/mol)" for c in meta["conformations"]),
        f"- **Primary Pocket Center**: ({c0['box']['center_x']}, {c0['box']['center_y']}, {c0['box']['center_z']}), size {c0['box']['size_x']} A",
        f"- **Key Pocket Residues (5.0 A)**: {', '.join(c0['pocket_residues'][:20])}",
        "",
        "## Rules to Qualify as a Verified Hit / Pearl",
        "1. Must be a real purchasable or approved small molecule (organic elements only, 0 PAINS alerts).",
        "2. Structural novelty: max Morgan Tanimoto < 0.40 against `known_actives.json`.",
        "3. Must beat the benchmark-calibrated `pearl_affinity_cutoff` across all crystal conformations.",
        "4. Must form >= 6 pocket contacts (<= 4.0 A) and >= 1 polar H-bond/contact (<= 3.5 A).",
        "",
        "## Verify Locally",
        f"`.venv\\Scripts\\python.exe tools\\verify_candidate.py --target {tid} --smiles \"<SMILES>\" --name \"<NAME>\"`",
    ]
    (t_dir / "agent.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare 3D receptor targets and ChEMBL actives.")
    parser.add_argument("--targets", default="all", help="Comma-separated target IDs or 'all'")
    args = parser.parse_args()
    selected = set(TARGET_SPECS.keys()) if args.targets == "all" else {t.strip() for t in args.targets.split(",") if t.strip()}

    TARGETS_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for tid, spec in TARGET_SPECS.items():
        if tid not in selected:
            continue
        print(f"[prepare] Target {tid} ({spec['name']})...")
        confs = [prepare_conformation(tid, c, spec["box_size"]) for c in spec["conformations"]]
        actives = fetch_chembl_actives(tid, spec["chembl_target_id"])
        meta = {
            "target_id": tid,
            "name": spec["name"],
            "gene": spec["gene"],
            "uniprot": spec["uniprot"],
            "chembl_target_id": spec["chembl_target_id"],
            "aging_rationale": spec["aging_rationale"],
            "n_known_actives": len(actives),
            "conformations": confs,
            "benchmark_passed": False,
            "pearl_affinity_cutoff": -8.5,
        }
        (TARGETS_DIR / tid / "target.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        write_agent_brief(tid, meta)
    print("[done] Targets prepared.")


if __name__ == "__main__":
    main()

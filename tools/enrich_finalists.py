"""CPU/CI finalist enrichment: 3C ADMET & off-target counter-docking + 3B retrosynthesis & PubChem vendors."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
from urllib.parse import quote

import gemmi
import numpy as np
import requests
from rdkit import Chem, DataStructs, RDConfig
from rdkit.Chem import AllChem, Crippen, Descriptors, FilterCatalog, QED, rdMolDescriptors

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(Path(RDConfig.RDContribDir) / "SA_Score"))

import sascorer  # type: ignore  # noqa: E402
from autobalance import _is_clinical_phase  # noqa: E402
from dock_core import morgan_fp, prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock  # noqa: E402
from prepare_targets import add_polar_hydrogens_pdb, pdb_lines_to_pdbqt  # noqa: E402
from pre_wetlab_3a import _boiled_egg_metrics, _catalog_alerts, chembl_similarity_radar  # noqa: E402

SCHEMA_VERSION = 2
TARGETS_DIR = ROOT_DIR / "targets"
OFFTARGETS_DIR = TARGETS_DIR / "_offtargets"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
STATE_DIR = ROOT_DIR / "state"
ENRICHMENT_PATH = STATE_DIR / "finalist_enrichment.json"
PURCHASABLE_PATH = STATE_DIR / "purchasable_hits.json"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"
DATA_JSON_PATH = ROOT_DIR / "docs" / "data.json"
VINA_EXE = resolve_vina_exe(ROOT_DIR)

_CAS_RE = re.compile(r"^\d{2,7}-\d{2}-\d$")
_KNOWN_SUPPLIERS = [
    "Sigma-Aldrich",
    "MilliporeSigma",
    "Enamine",
    "MolPort",
    "MedChemExpress",
    "Cayman Chemical",
    "Selleckchem",
    "TargetMol",
    "TCI",
    "Alfa Aesar",
    "ChemBridge",
    "Vitas-M",
    "Ambeed",
    "BLDpharm",
    "AK Scientific",
    "Aaron Chemicals",
    "Matrix Scientific",
    "Thermo Fisher",
    "LGC Standards",
    "Oakwood",
]

CORE_FINALISTS: list[dict[str, str]] = [
    {
        "id": "15pgdh_BROAD_02565",
        "target_id": "15pgdh",
        "mol_id": "BROAD_02565",
        "name": "losmapimod",
        "phase": "Phase 3",
        "smiles": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
    },
    {
        "id": "15pgdh_AI_PERI_08",
        "target_id": "15pgdh",
        "mol_id": "AI_PERI_08",
        "name": "AI_PERI_08",
        "smiles": "O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1",
    },
    {
        "id": "cd38_CD38_W3_02",
        "target_id": "cd38",
        "mol_id": "CD38_W3_02",
        "name": "CD38_W3_02",
        "smiles": "COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1",
    },
    {
        "id": "nlrp3_NLRP3_W3_12",
        "target_id": "nlrp3",
        "mol_id": "NLRP3_W3_12",
        "name": "NLRP3_W3_12",
        "smiles": "Cc1oc(-c2nn[nH]n2)cc1C(=O)Nc1ccc2c(c1)CCC(C)(C)O2",
    },
    {
        "id": "ephx2_BROAD_02802",
        "target_id": "ephx2",
        "mol_id": "BROAD_02802",
        "name": "MK-0557",
        "phase": "Phase 3",
        "smiles": "O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21",
    },
    {
        "id": "ephx2_CHEMBL2107826",
        "target_id": "ephx2",
        "mol_id": "CHEMBL2107826",
        "name": "VIBEGRON",
        "phase": "Launched",
        "smiles": "O=C(Nc1ccc(C[C@@H]2CC[C@H]([C@H](O)c3ccccc3)N2)cc1)[C@@H]1CCc2nccc(=O)n21",
    },
]

OFFTARGET_SPECS: list[dict[str, str]] = [
    {"id": "p38a", "pdb_id": "3FLY", "chain": "A", "ligand_resname": "FLY", "label": "p38α MAPK (MAPK14)"},
    {"id": "bst1", "pdb_id": "1ISG", "chain": "A", "ligand_resname": "AGS", "label": "BST-1 / CD157 (paralog CD38)"},
    {"id": "parp1", "pdb_id": "5DS3", "chain": "A", "ligand_resname": "09L", "label": "PARP-1 (NAD+)"},
    {"id": "sirt1", "pdb_id": "4ZZI", "chain": "A", "ligand_resname": "1NS", "label": "SIRT1 (NAD+)"},
]

AGING_COUNTER_TARGETS: list[tuple[str, str]] = [
    ("15pgdh", "15-PGDH"),
    ("cd38", "CD38"),
    ("nlrp3", "NLRP3"),
    ("nnmt", "NNMT"),
    ("sirt2", "SIRT2"),
]

_RXN_COOH = AllChem.ReactionFromSmarts("[CX3:1](=[OX1:2])[OX2H1:3]>>[CX3:1](=[OX1:2])[O-:3]")
_Q_TETRAZOLE_2H = Chem.MolFromSmarts("[c:1]1:[n:2]:[n:3]:[nH1:4]:[n:5]:1")
_Q_TETRAZOLE_1H = Chem.MolFromSmarts("[c:1]1:[nH1:2]:[n:3]:[n:4]:[n:5]:1")
_RXN_AMIDINE = AllChem.ReactionFromSmarts("[NX2:1]=[CX3:2]([NX3:3])[NX3:4]>>[N+H1:1]=[CX3:2]([NX3:3])[NX3:4]")
_RXN_TERT_AMINE = AllChem.ReactionFromSmarts("[NX3;H0;!$(NC=O);!$(NS=O);!$(N[a]);!$(N=*):1]>>[N+H1:1]")

_RETRO_RULES: list[tuple[str, str, str, Any]] = [
    (
        "amide",
        "Couplage amide (HATU/DIPEA, 1 étape)",
        "Amide coupling (HATU/DIPEA, 1 step)",
        AllChem.ReactionFromSmarts("[CX3;!R:1](=[OX1:2])-[NX3;!a:3]>>[C:1](=[O:2])O.[N:3]"),
    ),
    (
        "aryl_amine",
        "Couplage SNAr / Buchwald-Hartwig (1–2 étapes)",
        "SNAr / Buchwald-Hartwig coupling (1–2 steps)",
        AllChem.ReactionFromSmarts("[c:1]-[NX3;H1;!$(NC=O);!a:2]>>[c:1]Cl.[N:2]"),
    ),
    (
        "suzuki",
        "Couplage biaryle Suzuki (Pd, 1 étape)",
        "Biaryl Suzuki coupling (Pd, 1 step)",
        AllChem.ReactionFromSmarts("[c:1]-[c:2]>>[c:1]Br.[c:2]B(O)O"),
    ),
]


def dominant_ph74_smiles(smiles: str) -> tuple[str, int, str]:
    """Return dominant physiological pH 7.4 SMILES (with COOH & tetrazole anions), charge, and note."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return smiles, 0, "invalid"
    notes: list[str] = []
    for label, rxn in [
        ("COO- (pKa ~4.2)", _RXN_COOH),
        ("amidine+ (pKa >11)", _RXN_AMIDINE),
        ("amine3+ (pKa ~9.5)", _RXN_TERT_AMINE),
    ]:
        for _ in range(4):
            prods = rxn.RunReactants((mol,))
            if not prods:
                break
            cand = prods[0][0]
            try:
                Chem.SanitizeMol(cand)
            except Exception:
                break
            mol = cand
            notes.append(label)

    # Deprotonate 1H/2H 5-substituted tetrazoles (pKa ~4.9) cleanly without valence artifacts
    tet_hits = False
    rw = Chem.RWMol(mol)
    for q, pos in ((_Q_TETRAZOLE_2H, 3), (_Q_TETRAZOLE_1H, 1)):
        for match in rw.GetSubstructMatches(q):
            at = rw.GetAtomWithIdx(match[pos])
            at.SetFormalCharge(-1)
            at.SetNumExplicitHs(0)
            at.SetNoImplicit(True)
            tet_hits = True
    if tet_hits:
        cand_tet = rw.GetMol()
        try:
            Chem.SanitizeMol(cand_tet)
            mol = cand_tet
            notes.append("tétrazole- (pKa ~4.9)")
        except Exception:
            pass

    chg = int(Chem.GetFormalCharge(mol))
    return Chem.MolToSmiles(mol, isomericSmiles=True), chg, (", ".join(dict.fromkeys(notes)) or "neutre")


def _fmt_pdb_atom(ser: int, at: gemmi.Atom, rname: str, ch_name: str, seq_num: int) -> str:
    aname = at.name.strip()
    aname_fmt = f" {aname:<3s}" if len(aname) < 4 else f"{aname:<4s}"
    el = at.element.name.upper()
    return (
        f"ATOM  {ser:5d} {aname_fmt} {rname:>3s} {ch_name[0]:1s}{seq_num:4d}    "
        f"{at.pos.x:8.3f}{at.pos.y:8.3f}{at.pos.z:8.3f}  1.00{at.b_iso:6.2f}          {el:>2s}  \n"
    )


def ensure_offtarget_receptors(box_size: float = 22.0) -> list[dict[str, Any]]:
    """Download, extract chain A, protonate at pH 7.4, and prepare Vina PDBQT under targets/_offtargets/."""
    OFFTARGETS_DIR.mkdir(parents=True, exist_ok=True)
    metas: list[dict[str, Any]] = []
    for spec in OFFTARGET_SPECS:
        oid = spec["id"]
        o_dir = OFFTARGETS_DIR / oid
        o_dir.mkdir(parents=True, exist_ok=True)
        meta_path = o_dir / "meta.json"
        pdbqt_path = o_dir / "receptor.pdbqt"
        pdb_path = o_dir / "receptor.pdb"

        if meta_path.exists() and pdbqt_path.exists() and pdb_path.exists():
            metas.append(json.loads(meta_path.read_text(encoding="utf-8")))
            continue

        pdb_id = spec["pdb_id"].upper()
        raw_pdb = o_dir / f"{pdb_id}.pdb"
        if not raw_pdb.exists() or raw_pdb.stat().st_size == 0:
            url = f"https://files.rcsb.org/download/{pdb_id}.pdb"
            resp = requests.get(url, timeout=30)
            resp.raise_for_status()
            raw_pdb.write_bytes(resp.content)

        st = gemmi.read_structure(str(raw_pdb))
        model = st[0]
        target_chain_id = spec["chain"]
        lig_resname = spec["ligand_resname"].upper()

        lig_coords: list[list[float]] = []
        target_ch = None
        for ch in model:
            if target_chain_id and ch.name != target_chain_id:
                continue
            for res in ch:
                if res.name.strip().upper() == lig_resname:
                    target_ch = ch
                    for at in res:
                        if at.element.name != "H" and at.altloc in ("\x00", " ", "A"):
                            lig_coords.append([at.pos.x, at.pos.y, at.pos.z])
                    break
            if lig_coords:
                break

        if target_ch is None or not lig_coords:
            raise RuntimeError(f"Ligand {lig_resname} on chain {target_chain_id} missing in {pdb_id}")

        centroid = np.array(lig_coords, dtype=float).mean(axis=0)
        box = {
            "center_x": round(float(centroid[0]), 3),
            "center_y": round(float(centroid[1]), 3),
            "center_z": round(float(centroid[2]), 3),
            "size_x": float(box_size),
            "size_y": float(box_size),
            "size_z": float(box_size),
        }

        rec_lines: list[str] = []
        ser = 0
        for res in target_ch:
            if res.entity_type != gemmi.EntityType.Polymer:
                continue
            rname = res.name.strip().upper()
            for at in res:
                if at.altloc not in ("\x00", " ", "A") or at.element.name == "H":
                    continue
                ser += 1
                rec_lines.append(_fmt_pdb_atom(ser, at, rname, target_ch.name, res.seqid.num))

        protonated = add_polar_hydrogens_pdb(rec_lines, ph=7.4)
        pdb_path.write_text("".join(protonated), encoding="utf-8")
        pdb_lines_to_pdbqt(protonated, pdbqt_path)

        meta = {
            "id": oid,
            "pdb_id": pdb_id,
            "chain": target_ch.name,
            "ligand_resname": lig_resname,
            "label": spec["label"],
            "receptor_pdb": str(pdb_path.relative_to(ROOT_DIR)).replace("\\", "/"),
            "receptor_pdbqt": str(pdbqt_path.relative_to(ROOT_DIR)).replace("\\", "/"),
            "box": box,
        }
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        metas.append(meta)
    return metas


def collect_finalists() -> list[dict[str, str]]:
    """Collect the 4 core finalists plus any newly promoted STABLE_EXPLICIT candidates."""
    by_id: dict[str, dict[str, str]] = {c["id"]: dict(c) for c in CORE_FINALISTS}

    smiles_lookup: dict[str, dict[str, str]] = {}
    if DATA_JSON_PATH.exists():
        try:
            payload = json.loads(DATA_JSON_PATH.read_text(encoding="utf-8"))
            for t in payload.get("targets", []):
                tid = str(t.get("target_id") or "")
                for p in t.get("pearls", []):
                    pid = str(p.get("id") or "")
                    if pid and p.get("smiles"):
                        smiles_lookup[pid] = {
                            "id": pid,
                            "target_id": tid,
                            "mol_id": str(p.get("mol_id") or pid),
                            "name": str(p.get("name") or pid),
                            "smiles": str(p["smiles"]),
                        }
        except Exception:
            pass

    if GPU_MD_PATH.exists():
        try:
            gpu_md = json.loads(GPU_MD_PATH.read_text(encoding="utf-8"))
        except Exception:
            gpu_md = {}
        for gid, rec in gpu_md.items():
            if rec.get("verdict") != "STABLE_EXPLICIT" or gid in by_id:
                continue
            sub_file = SUBMISSIONS_DIR / f"{gid}.json"
            if sub_file.exists():
                try:
                    sub = json.loads(sub_file.read_text(encoding="utf-8"))
                    if sub.get("smiles"):
                        by_id[gid] = {
                            "id": gid,
                            "target_id": str(sub.get("target_id") or rec.get("target_id") or ""),
                            "mol_id": str(sub.get("mol_id") or rec.get("mol_id") or gid),
                            "name": str(sub.get("name") or rec.get("name") or gid),
                            "smiles": str(sub["smiles"]),
                        }
                        continue
                except Exception:
                    pass
            if gid in smiles_lookup:
                by_id[gid] = smiles_lookup[gid]

    return list(by_id.values())


def compute_admet_full(smiles: str) -> dict[str, Any]:
    """Compute pH 7.4 state, SA score, solubility, hERG/CYP heuristics, PAINS/Brenk/NIH, and ChEMBL radar."""
    ph74_smi, chg, ion_note = dominant_ph74_smiles(smiles)
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Invalid SMILES: {smiles}")

    mw = round(Descriptors.MolWt(mol), 2)
    wlogp = round(Crippen.MolLogP(mol), 2)
    tpsa = round(rdMolDescriptors.CalcTPSA(mol), 2)
    hbd = int(rdMolDescriptors.CalcNumHBD(mol))
    hba = int(rdMolDescriptors.CalcNumHBA(mol))
    rotb = int(rdMolDescriptors.CalcNumRotatableBonds(mol))
    fsp3 = round(rdMolDescriptors.CalcFractionCSP3(mol), 3)
    qed_val = round(QED.qed(mol), 4)
    sa_val = round(float(sascorer.calculateScore(mol)), 2)

    lipinski_viol = int(mw > 500) + int(wlogp > 5) + int(hbd > 5) + int(hba > 10)
    veber_ok = (tpsa <= 140.0) and (rotb <= 10)
    pfizer_3_75 = (wlogp > 3.0) and (tpsa < 75.0)

    n_heavy = max(1, mol.GetNumHeavyAtoms())
    arom_prop = sum(1 for a in mol.GetAtoms() if a.GetIsAromatic()) / n_heavy
    logs = round(0.16 - 0.63 * wlogp - 0.0062 * mw + 0.066 * rotb - 0.74 * arom_prop, 2)
    if logs > -2.0:
        sol_cls = "Très soluble"
    elif logs > -4.0:
        sol_cls = "Soluble"
    elif logs > -6.0:
        sol_cls = "Modérément soluble"
    else:
        sol_cls = "Peu soluble"

    if chg > 0 and wlogp > 3.5 and tpsa < 75.0:
        herg = "ÉLEVÉ"
    elif wlogp > 4.0 or (chg > 0 and wlogp > 2.5):
        herg = "MODÉRÉ"
    else:
        herg = "FAIBLE"

    heme_azole = mol.HasSubstructMatch(Chem.MolFromSmarts("[nX2]1[c,n]cc[c,n]1"))
    if wlogp > 4.5 or (heme_azole and chg >= 0 and wlogp > 3.0):
        cyp = "ÉLEVÉ"
    elif wlogp > 3.5 or mw > 450.0:
        cyp = "MODÉRÉ"
    else:
        cyp = "FAIBLE"

    pains = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS)
    brenk = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.BRENK)
    nih = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.NIH)
    gi_ok, bbb_ok, bbb_note = _boiled_egg_metrics(tpsa, wlogp, chg)
    radar = chembl_similarity_radar(smiles, cutoff=70)
    if not radar.get("ok"):
        radar = chembl_similarity_radar(smiles, cutoff=70)

    return {
        "ph74_smiles": ph74_smi,
        "formal_charge": chg,
        "ionization_note": ion_note,
        "mw": mw,
        "wlogp": wlogp,
        "tpsa": tpsa,
        "hbd": hbd,
        "hba": hba,
        "rotb": rotb,
        "fsp3": fsp3,
        "qed": qed_val,
        "sa_score": sa_val,
        "lipinski_violations": lipinski_viol,
        "veber_ok": veber_ok,
        "pfizer_3_75_flag": pfizer_3_75,
        "esol_logs": logs,
        "solubility_class": sol_cls,
        "gi_absorption_ok": gi_ok,
        "bbb_penetrant": bbb_ok,
        "bbb_note": bbb_note,
        "herg_risk": herg,
        "cyp_risk": cyp,
        "pains": pains,
        "brenk": brenk,
        "nih": nih,
        "chembl_radar": radar,
    }


def _dock_panel_task(task: tuple[str, str, str, str, dict, str, int]) -> dict[str, Any]:
    kind, rec_id, label, pdbqt_rel, box, lig_pdbqt, exhaustiveness = task
    dk = run_vina_dock(
        VINA_EXE,
        ROOT_DIR / pdbqt_rel,
        lig_pdbqt,
        box,
        exhaustiveness=exhaustiveness,
        seed=42,
        cpu=1,
        timeout_s=600,
    )
    return {
        "kind": kind,
        "id": rec_id,
        "label": label,
        "ok": bool(dk.get("ok")),
        "affinity_kcal": dk.get("affinity_kcal"),
    }


def compute_selectivity_panel(
    on_target_id: str,
    ph74_smiles: str,
    offtarget_metas: list[dict[str, Any]],
    workers: int = 4,
    exhaustiveness: int = 8,
) -> dict[str, Any]:
    """Dock physiological pH 7.4 ligand across off-targets + aging targets via Vina."""
    mol = Chem.MolFromSmiles(ph74_smiles)
    lig_pdbqt, err = prepare_ligand_pdbqt(mol, seed=42)
    if not lig_pdbqt:
        raise RuntimeError(f"Ligand PDBQT failed: {err}")

    tasks: list[tuple[str, str, str, str, dict, str, int]] = []
    for om in offtarget_metas:
        tasks.append(("offtarget", om["id"], om["label"], om["receptor_pdbqt"], om["box"], lig_pdbqt, exhaustiveness))

    for tid, tlabel in AGING_COUNTER_TARGETS:
        t_json = TARGETS_DIR / tid / "target.json"
        if not t_json.exists():
            continue
        meta = json.loads(t_json.read_text(encoding="utf-8"))
        c0 = (meta.get("conformations") or [None])[0]
        if not c0:
            continue
        tasks.append(("aging", tid, tlabel, c0["receptor_pdbqt"], c0["box"], lig_pdbqt, exhaustiveness))

    if on_target_id and not any(t[1] == on_target_id for t in tasks):
        t_json = TARGETS_DIR / on_target_id / "target.json"
        if t_json.exists():
            meta = json.loads(t_json.read_text(encoding="utf-8"))
            c0 = (meta.get("conformations") or [None])[0]
            if c0:
                tasks.append((
                    "aging",
                    on_target_id,
                    str(meta.get("gene") or on_target_id.upper()),
                    c0["receptor_pdbqt"],
                    c0["box"],
                    lig_pdbqt,
                    exhaustiveness,
                ))

    results: list[dict[str, Any]] = []
    if workers > 1 and len(tasks) > 1:
        with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
            for fut in as_completed([pool.submit(_dock_panel_task, t) for t in tasks]):
                results.append(fut.result())
    else:
        for t in tasks:
            results.append(_dock_panel_task(t))

    scores: dict[str, dict[str, Any]] = {
        r["id"]: {"kind": r["kind"], "label": r["label"], "affinity_kcal": r["affinity_kcal"]}
        for r in results
        if r.get("ok") and r.get("affinity_kcal") is not None
    }
    on_score = (scores.get(on_target_id) or {}).get("affinity_kcal")
    off_rows = [
        (rid, info["label"], float(info["affinity_kcal"]))
        for rid, info in scores.items()
        if rid != on_target_id and info.get("affinity_kcal") is not None
    ]
    off_rows.sort(key=lambda x: x[2])

    best_off_id, best_off_label, best_off_kcal = off_rows[0] if off_rows else (None, None, None)
    delta = (
        round(float(on_score) - float(best_off_kcal), 2)
        if (on_score is not None and best_off_kcal is not None)
        else None
    )
    return {
        "on_target_id": on_target_id,
        "on_target_kcal": on_score,
        "best_offtarget_id": best_off_id,
        "best_offtarget_label": best_off_label,
        "best_offtarget_kcal": best_off_kcal,
        "selectivity_delta_kcal": delta,
        "scores": scores,
    }


def _collect_strings(obj: Any, limit: int = 800) -> list[str]:
    """Recursively collect compact strings from a PubChem JSON structure."""
    out: list[str] = []
    stack: list[Any] = [obj]
    while stack and len(out) < limit:
        cur = stack.pop()
        if isinstance(cur, str):
            s = cur.strip()
            if s:
                out.append(s)
        elif isinstance(cur, dict):
            for v in cur.values():
                stack.append(v)
        elif isinstance(cur, list):
            for v in reversed(cur):
                stack.append(v)
    return out


def _pubchem_get(url: str, params: dict[str, Any] | None = None, timeout: int = 12) -> requests.Response | None:
    """HTTP GET with polite rate-limit sleep and 429/503 exponential backoff."""
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, timeout=timeout)
            time.sleep(0.35)
            if r.status_code in (429, 503):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(0.8)
    return None


def _pubchem_lookup_smiles(smiles: str) -> dict[str, Any]:
    """Query PubChem PUG-REST, CAS synonyms, and PUG-View Chemical Vendors for a SMILES."""
    enc = quote(smiles, safe="")
    out: dict[str, Any] = {
        "smiles": smiles,
        "pubchem_cid": 0,
        "cas": "",
        "inchikey": "",
        "iupac_name": "",
        "has_vendors": False,
        "vendor_count": 0,
        "top_vendors": [],
        "vendors_url": "",
    }
    try:
        r = _pubchem_get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{enc}/cids/JSON",
            timeout=12,
        )
        if r is None or r.status_code != 200:
            return out
        cids = ((r.json() or {}).get("IdentifierList") or {}).get("CID") or []
        cid = int(cids[0]) if cids and int(cids[0]) > 0 else 0
        if cid <= 0:
            return out
        out["pubchem_cid"] = cid
        out["vendors_url"] = f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}#section=Chemical-Vendors"

        pr = _pubchem_get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/InChIKey,IUPACName/JSON",
            timeout=12,
        )
        if pr is not None and pr.status_code == 200:
            props = ((pr.json() or {}).get("PropertyTable") or {}).get("Properties") or []
            if props:
                out["inchikey"] = str(props[0].get("InChIKey") or "")
                out["iupac_name"] = str(props[0].get("IUPACName") or "")

        sr = _pubchem_get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/synonyms/JSON",
            timeout=12,
        )
        if sr is not None and sr.status_code == 200:
            infos = ((sr.json() or {}).get("InformationList") or {}).get("Information") or []
            syns = (infos[0].get("Synonym") or []) if infos else []
            for syn in syns[:120]:
                s = str(syn or "").strip()
                if _CAS_RE.match(s):
                    out["cas"] = s
                    break

        vr = _pubchem_get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON?heading=Chemical+Vendors",
            timeout=12,
        )
        if vr is not None and vr.status_code == 200:
            rec = (vr.json() or {}).get("Record") or {}
            secs = rec.get("Section") or []
            refs = rec.get("Reference") or []
            out["has_vendors"] = bool(secs or refs)
            raw_sources = [str(rf.get("SourceName") or "").strip() for rf in refs if isinstance(rf, dict)]
            text_blob = " | ".join(raw_sources + _collect_strings(secs))
            matched_vendors: list[str] = []
            lower_blob = text_blob.lower()
            for sup in _KNOWN_SUPPLIERS:
                if sup.lower() in lower_blob and sup not in matched_vendors:
                    matched_vendors.append(sup)
            for src_name in raw_sources:
                if src_name and src_name not in matched_vendors and len(matched_vendors) < 8:
                    matched_vendors.append(src_name)
            out["top_vendors"] = matched_vendors[:6]
            out["vendor_count"] = max(len(matched_vendors), len([s for s in raw_sources if s]))
    except Exception:
        pass
    return out


def compute_dual_scoring(
    target_id: str,
    smiles: str,
    ph74_smiles: str,
    wlogp: float,
    vina_kcal: float | None = None,
) -> dict[str, Any]:
    """Compute Vina + Vinardo dual scoring, Ligand Efficiency (LE), and Lipophilic LE (LLE)."""
    mol = Chem.MolFromSmiles(ph74_smiles or smiles) or Chem.MolFromSmiles(smiles)
    if mol is None:
        return {}
    n_heavy = max(1, mol.GetNumHeavyAtoms())

    t_json = TARGETS_DIR / target_id / "target.json"
    vinardo_kcal: float | None = None
    eff_vina = float(vina_kcal) if vina_kcal is not None else None
    if t_json.exists():
        try:
            meta = json.loads(t_json.read_text(encoding="utf-8"))
            c0 = (meta.get("conformations") or [None])[0]
            if c0:
                lig_pdbqt, _ = prepare_ligand_pdbqt(mol, seed=42)
                if lig_pdbqt:
                    rec_pdbqt = ROOT_DIR / c0["receptor_pdbqt"]
                    if eff_vina is None:
                        dk_v = run_vina_dock(
                            VINA_EXE, rec_pdbqt, lig_pdbqt, c0["box"],
                            exhaustiveness=8, seed=42, cpu=1, timeout_s=300, scoring="vina",
                        )
                        if dk_v.get("ok") and dk_v.get("affinity_kcal") is not None:
                            eff_vina = float(dk_v["affinity_kcal"])
                    dk_vin = run_vina_dock(
                        VINA_EXE, rec_pdbqt, lig_pdbqt, c0["box"],
                        exhaustiveness=6, seed=42, cpu=1, timeout_s=300, scoring="vinardo",
                    )
                    if dk_vin.get("ok") and dk_vin.get("affinity_kcal") is not None:
                        vinardo_kcal = round(float(dk_vin["affinity_kcal"]), 3)
        except Exception:
            pass

    dual_consensus = (
        round(0.5 * (eff_vina + vinardo_kcal), 2)
        if (eff_vina is not None and vinardo_kcal is not None)
        else None
    )
    le = round(-eff_vina / n_heavy, 3) if eff_vina is not None else None
    lle = round(((-eff_vina) / 1.364) - float(wlogp), 2) if eff_vina is not None else None
    return {
        "vina_kcal": round(eff_vina, 3) if eff_vina is not None else None,
        "vinardo_kcal": vinardo_kcal,
        "dual_consensus_kcal": dual_consensus,
        "n_heavy_atoms": n_heavy,
        "le": le,
        "lle": lle,
    }


def _fetch_pubchem_similar_analogs(lead_smiles: str, lead_ik: str, lead_fp: Any) -> list[dict[str, Any]]:
    """Query PubChem FastSimilarity 2D (78% then 65% fallback) and filter drug-like analogs."""
    enc = quote(lead_smiles, safe="")
    cids: list[int] = []
    for thresh in (78, 65):
        try:
            r = requests.get(
                f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/fastsimilarity_2d/smiles/{enc}/cids/JSON",
                params={"Threshold": thresh, "MaxRecords": 25},
                timeout=14,
            )
            time.sleep(0.3)
            data = r.json() if r.status_code in (200, 202) else {}
            if r.status_code == 202:
                lkey = ((data or {}).get("Waiting") or {}).get("ListKey")
                if lkey:
                    for _ in range(2):
                        time.sleep(2.0)
                        pr = requests.get(
                            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/listkey/{lkey}/cids/JSON",
                            timeout=12,
                        )
                        if pr.status_code == 200:
                            data = pr.json()
                            break
            raw_cids = ((data or {}).get("IdentifierList") or {}).get("CID") or []
            cids = [int(c) for c in raw_cids if int(c) > 0][:25]
            if cids:
                break
        except Exception:
            continue

    if not cids:
        return []

    analogs: list[dict[str, Any]] = []
    seen_ik = {lead_ik}
    try:
        csv_cids = ",".join(str(c) for c in cids[:20])
        pr = requests.get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{csv_cids}/property/CanonicalSMILES,ConnectivitySMILES,InChIKey,MolecularWeight/JSON",
            timeout=14,
        )
        time.sleep(0.3)
        if pr.status_code != 200:
            return []
        props = ((pr.json() or {}).get("PropertyTable") or {}).get("Properties") or []
        for p in props:
            smi = str(p.get("CanonicalSMILES") or p.get("ConnectivitySMILES") or "").strip()
            ik = str(p.get("InChIKey") or "").strip()
            if not smi or (ik and ik in seen_ik):
                continue
            mol = Chem.MolFromSmiles(smi)
            if mol is None:
                continue
            mw = Descriptors.MolWt(mol)
            if mw < 180 or mw > 580 or _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS):
                continue
            ik_rd = Chem.MolToInchiKey(mol)
            if ik_rd in seen_ik:
                continue
            sim = round(float(DataStructs.TanimotoSimilarity(lead_fp, morgan_fp(mol))), 3)
            if sim < 0.55 or sim >= 0.96:
                continue
            seen_ik.add(ik_rd)
            analogs.append(
                {
                    "id": f"CID_{p.get('CID')}",
                    "pubchem_cid": int(p.get("CID") or 0),
                    "smiles": Chem.MolToSmiles(mol, isomericSmiles=True),
                    "inchi_key": ik_rd,
                    "tanimoto_to_lead": sim,
                    "origin": "PubChem-2D",
                }
            )
    except Exception:
        return []
    return analogs


def _generate_local_sar_analogs(lead_smiles: str, lead_ik: str, lead_fp: Any) -> list[dict[str, Any]]:
    """Generate clean medicinal-chemistry analog perturbations via RDKit when PubChem has 0 hits."""
    mol = Chem.MolFromSmiles(lead_smiles)
    if mol is None:
        return []
    transforms = [
        ("aryl_F", AllChem.ReactionFromSmarts("[cH1:1]>>[c:1]F")),
        ("aryl_Me", AllChem.ReactionFromSmarts("[cH1:1]>>[c:1]C")),
        ("aryl_Cl", AllChem.ReactionFromSmarts("[cH1:1]>>[c:1]Cl")),
        ("oh_to_f", AllChem.ReactionFromSmarts("[c:1][OX2H1]>>[c:1]F")),
        ("me_to_cf3", AllChem.ReactionFromSmarts("[c:1][CH3:2]>>[c:1]C(F)(F)F")),
    ]
    seen_ik = {lead_ik}
    out: list[dict[str, Any]] = []
    for tag, rxn in transforms:
        try:
            prods = rxn.RunReactants((mol,))
        except Exception:
            continue
        for tup in prods[:6]:
            cand = Chem.Mol(tup[0])
            try:
                Chem.SanitizeMol(cand)
            except Exception:
                continue
            ik = Chem.MolToInchiKey(cand)
            if ik in seen_ik:
                continue
            mw = Descriptors.MolWt(cand)
            if mw < 180 or mw > 580 or _catalog_alerts(cand, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS):
                continue
            sim = round(float(DataStructs.TanimotoSimilarity(lead_fp, morgan_fp(cand))), 3)
            if sim < 0.55 or sim >= 0.99:
                continue
            seen_ik.add(ik)
            out.append(
                {
                    "id": f"SAR_{tag}_{len(out)+1}",
                    "pubchem_cid": 0,
                    "smiles": Chem.MolToSmiles(cand, isomericSmiles=True),
                    "inchi_key": ik,
                    "tanimoto_to_lead": sim,
                    "origin": f"RDKit-{tag}",
                }
            )
            if len(out) >= 8:
                return out
    return out


def _generate_negative_control(lead_smiles: str, lead_ik: str) -> tuple[str, str, str]:
    """Build a steric or H-bond-blocking derivative expected to weaken pocket binding."""
    mol = Chem.MolFromSmiles(lead_smiles)
    if mol is None:
        return "", "", "invalid"
    rules = [
        (
            "tBu_ester_COOH",
            "tert-Butyl ester masks catalytic -COOH H-bond/salt-bridge interaction",
            AllChem.ReactionFromSmarts("[CX3:1](=[OX1:2])[OX2H1:3]>>[C:1](=[O:2])[O:3]C(C)(C)C"),
        ),
        (
            "N_methyl_amide_blocker",
            "N-methylation removes amide/amine NH hydrogen-bond donor in pocket",
            AllChem.ReactionFromSmarts("[NX3;H1:1]>>[N:1]C"),
        ),
        (
            "O_methyl_phenol_blocker",
            "O-methylation caps phenolic OH hydrogen-bond donor",
            AllChem.ReactionFromSmarts("[c:1][OX2H1:2]>>[c:1][O:2]C"),
        ),
        (
            "aryl_tBu_steric_clash",
            "Steric tert-butyl substitution induces pocket clash",
            AllChem.ReactionFromSmarts("[cH1:1]>>[c:1]C(C)(C)C"),
        ),
    ]
    for tag, rationale, rxn in rules:
        try:
            prods = rxn.RunReactants((mol,))
        except Exception:
            continue
        for tup in prods:
            cand = Chem.Mol(tup[0])
            try:
                Chem.SanitizeMol(cand)
            except Exception:
                continue
            if Chem.MolToInchiKey(cand) == lead_ik:
                continue
            return Chem.MolToSmiles(cand, isomericSmiles=True), tag, rationale
    return "", "", "none"


def _dock_dual_pair(task: tuple[str, str, dict, str, str, int]) -> dict[str, Any]:
    """Worker-safe Vina + Vinardo docking pair on one receptor conformation."""
    item_id, rec_pdbqt_rel, box, lig_pdbqt, need_vina, exhaustiveness = task
    rec_path = ROOT_DIR / rec_pdbqt_rel
    vina_sc = None
    if need_vina == "yes":
        dk_v = run_vina_dock(
            VINA_EXE, rec_path, lig_pdbqt, box,
            exhaustiveness=exhaustiveness, seed=42, cpu=1, timeout_s=240, scoring="vina",
        )
        if dk_v.get("ok") and dk_v.get("affinity_kcal") is not None:
            vina_sc = round(float(dk_v["affinity_kcal"]), 3)
    dk_vin = run_vina_dock(
        VINA_EXE, rec_path, lig_pdbqt, box,
        exhaustiveness=exhaustiveness, seed=42, cpu=1, timeout_s=240, scoring="vinardo",
    )
    vinardo_sc = (
        round(float(dk_vin["affinity_kcal"]), 3)
        if dk_vin.get("ok") and dk_vin.get("affinity_kcal") is not None
        else None
    )
    return {"id": item_id, "vina_kcal": vina_sc, "vinardo_kcal": vinardo_sc}


def compute_sar_panel(
    target_id: str,
    lead_smiles: str,
    lead_vina_kcal: float | None,
    max_analogs: int = 4,
    workers: int = 4,
) -> dict[str, Any]:
    """Assemble 4 docked SAR analogs (checking PubChem stock/CAS) + 1 matched negative control."""
    lead_mol = Chem.MolFromSmiles(lead_smiles)
    if lead_mol is None:
        return {"analogs": [], "negative_control": None}
    lead_ik = Chem.MolToInchiKey(lead_mol)
    lead_fp = morgan_fp(lead_mol)

    t_json = TARGETS_DIR / target_id / "target.json"
    if not t_json.exists():
        return {"analogs": [], "negative_control": None}
    meta = json.loads(t_json.read_text(encoding="utf-8"))
    c0 = (meta.get("conformations") or [None])[0]
    if not c0:
        return {"analogs": [], "negative_control": None}
    rec_pdbqt_rel = str(c0["receptor_pdbqt"])
    rec_pdbqt = ROOT_DIR / rec_pdbqt_rel
    box = c0["box"]

    raw_pool = _fetch_pubchem_similar_analogs(lead_smiles, lead_ik, lead_fp)
    if len(raw_pool) < max_analogs:
        raw_pool.extend(_generate_local_sar_analogs(lead_smiles, lead_ik, lead_fp))

    # Deduplicate by InChIKey and keep top 6 diverse candidates
    pool: list[dict[str, Any]] = []
    seen = {lead_ik}
    for item in raw_pool:
        if item["inchi_key"] in seen:
            continue
        seen.add(item["inchi_key"])
        pool.append(item)
        if len(pool) >= 6:
            break

    prep_by_id: dict[str, tuple[dict[str, Any], int]] = {}
    tasks: list[tuple[str, str, dict, str, str, int]] = []
    for item in pool:
        smi = item["smiles"]
        ph74_smi, _, _ = dominant_ph74_smiles(smi)
        dmol = Chem.MolFromSmiles(ph74_smi) or Chem.MolFromSmiles(smi)
        if dmol is None:
            continue
        lig_pdbqt, _ = prepare_ligand_pdbqt(dmol, seed=42)
        if not lig_pdbqt:
            continue
        prep_by_id[item["id"]] = (item, max(1, dmol.GetNumHeavyAtoms()))
        tasks.append((item["id"], rec_pdbqt_rel, box, lig_pdbqt, "yes", 4))

    dock_results: dict[str, dict[str, Any]] = {}
    if workers > 1 and len(tasks) > 1:
        with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool_exec:
            for fut in as_completed([pool_exec.submit(_dock_dual_pair, t) for t in tasks]):
                r = fut.result()
                dock_results[r["id"]] = r
    else:
        for t in tasks:
            r = _dock_dual_pair(t)
            dock_results[r["id"]] = r

    docked: list[dict[str, Any]] = []
    for item_id, (item, n_heavy) in prep_by_id.items():
        dr = dock_results.get(item_id) or {}
        vina_sc = dr.get("vina_kcal")
        if vina_sc is None:
            continue
        le = round(-float(vina_sc) / n_heavy, 3)
        docked.append(
            {
                **item,
                "role": "sar_analog",
                "vina_kcal": vina_sc,
                "vinardo_kcal": dr.get("vinardo_kcal"),
                "le": le,
            }
        )

    # Check commercial sourcing on docked candidates (preferring stock + strong binding)
    for d in docked:
        pub = _pubchem_lookup_smiles(d["smiles"])
        d["pubchem_cid"] = pub.get("pubchem_cid") or d.get("pubchem_cid") or 0
        d["cas"] = pub.get("cas") or ""
        d["has_vendors"] = bool(pub.get("has_vendors"))
        d["top_vendors"] = pub.get("top_vendors") or []
        d["vendors_url"] = pub.get("vendors_url") or ""

    # Pick negative control from weakest docked close analog if delta_vina >= +1.2 kcal/mol
    neg_ctrl: dict[str, Any] | None = None
    ref_vina = float(lead_vina_kcal) if lead_vina_kcal is not None else (
        min((d["vina_kcal"] for d in docked), default=0.0)
    )
    weak_pool = [d for d in docked if (d["vina_kcal"] - ref_vina) >= 1.2]
    if weak_pool:
        weak_pool.sort(key=lambda x: x["vina_kcal"], reverse=True)
        chosen_neg = dict(weak_pool[0])
        chosen_neg["role"] = "negative_control"
        chosen_neg["delta_vina_kcal"] = round(chosen_neg["vina_kcal"] - ref_vina, 2)
        chosen_neg["rationale"] = (
            f"Close structural analog ({chosen_neg['tanimoto_to_lead']} Tanimoto) predicted "
            f"+{chosen_neg['delta_vina_kcal']} kcal/mol weaker than lead — empirical negative control."
        )
        neg_ctrl = chosen_neg
        docked = [d for d in docked if d["id"] != chosen_neg["id"]]
    else:
        neg_smi, neg_tag, neg_rat = _generate_negative_control(lead_smiles, lead_ik)
        if neg_smi:
            ph74_n, _, _ = dominant_ph74_smiles(neg_smi)
            nmol = Chem.MolFromSmiles(ph74_n) or Chem.MolFromSmiles(neg_smi)
            if nmol is not None:
                lig_n, _ = prepare_ligand_pdbqt(nmol, seed=42)
                if lig_n:
                    dk_nv = run_vina_dock(
                        VINA_EXE, rec_pdbqt, lig_n, box,
                        exhaustiveness=6, seed=42, cpu=1, timeout_s=240, scoring="vina",
                    )
                    if dk_nv.get("ok") and dk_nv.get("affinity_kcal") is not None:
                        nv_sc = round(float(dk_nv["affinity_kcal"]), 3)
                        neg_ctrl = {
                            "id": f"NEG_{neg_tag}",
                            "role": "negative_control",
                            "smiles": neg_smi,
                            "vina_kcal": nv_sc,
                            "delta_vina_kcal": round(nv_sc - ref_vina, 2),
                            "le": round(-nv_sc / max(1, nmol.GetNumHeavyAtoms()), 3),
                            "pubchem_cid": 0,
                            "cas": "",
                            "has_vendors": False,
                            "origin": f"RDKit-{neg_tag}",
                            "rationale": neg_rat,
                        }

    docked.sort(key=lambda x: (0 if x.get("has_vendors") else 1, x["vina_kcal"]))
    return {
        "analogs": docked[:max_analogs],
        "negative_control": neg_ctrl,
    }


def compute_retrosynthesis(smiles: str) -> dict[str, Any]:
    """Check commercial whole-molecule stock or apply 1-2 step RDKit retrosynthesis + PubChem Vendors."""
    whole = _pubchem_lookup_smiles(smiles)
    if whole["pubchem_cid"] > 0 and whole["has_vendors"]:
        return {
            "status": "in_stock_whole_molecule",
            "n_steps": 0,
            "route_fr": "Disponible tel quel sur catalogue commercial (aucune synthèse requise)",
            "route_en": "Available as whole catalog compound (no custom synthesis required)",
            "pubchem_cid": whole["pubchem_cid"],
            "cas": whole["cas"],
            "has_vendors": True,
            "top_vendors": whole["top_vendors"],
            "vendors_url": whole["vendors_url"],
            "building_blocks": [whole],
        }

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return {"status": "invalid_smiles", "n_steps": None, "building_blocks": []}

    best_pair: tuple[str, str, str, str, str] | None = None
    best_min_heavy = -1
    for rule_id, route_fr, route_en, rxn in _RETRO_RULES:
        prods = rxn.RunReactants((mol,))
        for pair in prods:
            if len(pair) != 2:
                continue
            try:
                p0, p1 = Chem.Mol(pair[0]), Chem.Mol(pair[1])
                Chem.SanitizeMol(p0)
                Chem.SanitizeMol(p1)
                h0, h1 = p0.GetNumHeavyAtoms(), p1.GetNumHeavyAtoms()
                if min(h0, h1) < 6:
                    continue
                s0 = Chem.MolToSmiles(p0, isomericSmiles=True)
                s1 = Chem.MolToSmiles(p1, isomericSmiles=True)
                if min(h0, h1) > best_min_heavy:
                    best_min_heavy = min(h0, h1)
                    best_pair = (rule_id, route_fr, route_en, s0, s1)
            except Exception:
                continue
        if best_pair is not None:
            break

    if best_pair is None:
        return {
            "status": "no_simple_disconnection",
            "n_steps": 3,
            "route_fr": "Synthèse multi-étapes (pas de coupure amide / SNAr / Suzuki directe)",
            "route_en": "Multi-step synthesis (no direct amide / SNAr / Suzuki disconnection)",
            "pubchem_cid": whole["pubchem_cid"],
            "cas": whole["cas"],
            "has_vendors": whole["has_vendors"],
            "top_vendors": whole["top_vendors"],
            "vendors_url": whole["vendors_url"],
            "building_blocks": [],
        }

    rule_id, route_fr, route_en, s0, s1 = best_pair
    bb0 = _pubchem_lookup_smiles(s0)
    bb1 = _pubchem_lookup_smiles(s1)
    n_in_stock = sum(1 for b in (bb0, bb1) if b["has_vendors"] or b["pubchem_cid"] > 0)
    return {
        "status": "retrosynthesis_1_2_steps",
        "rule": rule_id,
        "n_steps": 1 if rule_id == "amide" else 2,
        "route_fr": route_fr,
        "route_en": route_en,
        "pubchem_cid": whole["pubchem_cid"],
        "cas": whole["cas"],
        "has_vendors": whole["has_vendors"],
        "top_vendors": whole["top_vendors"],
        "vendors_url": whole["vendors_url"],
        "n_blocks_found_pubchem": n_in_stock,
        "building_blocks": [bb0, bb1],
    }


def _sourcing_from_retro(retro: dict[str, Any]) -> dict[str, Any]:
    cid = int(retro.get("pubchem_cid") or 0)
    has_v = bool(retro.get("has_vendors"))
    cas = str(retro.get("cas") or "")
    top_v = list(retro.get("top_vendors") or [])
    v_url = str(retro.get("vendors_url") or "")
    bbs = retro.get("building_blocks") or []
    if cid == 0 and bbs and retro.get("status") == "in_stock_whole_molecule":
        b0 = bbs[0]
        cid = int(b0.get("pubchem_cid") or 0)
        has_v = bool(b0.get("has_vendors"))
        cas = str(b0.get("cas") or cas)
        top_v = list(b0.get("top_vendors") or top_v)
        v_url = str(b0.get("vendors_url") or v_url)
    return {
        "in_stock": bool(has_v and cid > 0),
        "pubchem_cid": cid,
        "cas": cas,
        "top_vendors": top_v,
        "vendors_url": v_url,
    }


def _catalog_phase_rank(phase: Any) -> int:
    pl = str(phase or "").strip().lower()
    if pl in {"otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"}:
        return 0
    if "phase 3" in pl:
        return 1
    return 2


def build_purchasable_catalog(workers: int = 4, force: bool = False) -> int:
    """Scan OTC & clinical repurposing hits across validated targets and cache stock/CAS + Vinardo/LE/LLE."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    cached_by_id: dict[str, dict[str, Any]] = {}
    if PURCHASABLE_PATH.exists():
        try:
            old = json.loads(PURCHASABLE_PATH.read_text(encoding="utf-8"))
            for item in old.get("items") or []:
                if item.get("id"):
                    cached_by_id[str(item["id"])] = item
        except Exception:
            cached_by_id = {}

    pool: list[tuple[int, int, float, dict[str, Any]]] = []
    seen_ids: set[str] = set()

    # Always include clinical core finalists first (skipping legacy de novo benchmarks)
    for cf in CORE_FINALISTS:
        ph = str(cf.get("phase") or "")
        if not _is_clinical_phase(ph):
            continue
        seen_ids.add(cf["id"])
        pool.append((0, _catalog_phase_rank(ph), -10.0, {
            "id": cf["id"],
            "target_id": cf["target_id"],
            "target_name": cf["target_id"].upper(),
            "mol_id": cf["mol_id"],
            "name": cf["name"],
            "smiles": cf["smiles"],
            "source": "BroadHub",
            "phase": ph,
            "vina_kcal": None,
            "md_verdict": "STABLE_EXPLICIT",
            "audit_verdict": "PROMISING_NOVEL",
        }))

    if DATA_JSON_PATH.exists():
        try:
            data = json.loads(DATA_JSON_PATH.read_text(encoding="utf-8"))
        except Exception:
            data = {}
        for t in data.get("targets", []):
            if not t.get("benchmark_passed"):
                continue
            tid = str(t.get("target_id") or "")
            tname = str(t.get("name") or tid.upper())
            t_cands: list[tuple[int, int, float, dict[str, Any]]] = []
            merged_rows: list[dict[str, Any]] = list(t.get("pearls", []))
            pearl_ids = {str(x.get("id") or "") for x in merged_rows}
            for h in t.get("top_hits", []):
                hid = str(h.get("id") or "")
                if hid and hid not in pearl_ids:
                    merged_rows.append(h)
            for p in merged_rows:
                pid = str(p.get("id") or "")
                smi = str(p.get("smiles") or "")
                if not pid or not smi or pid in seen_ids:
                    continue
                ph = str(p.get("phase") or "")
                if not _is_clinical_phase(ph):
                    continue
                av = str(p.get("audit_verdict") or "")
                if av == "REJECTED_CLINICAL_SAFETY":
                    continue
                mdv = str(p.get("md_verdict") or "")
                src = str(p.get("source") or "")
                ph_rank = _catalog_phase_rank(ph)
                if mdv == "STABLE_EXPLICIT":
                    tier = 0
                elif av == "PROMISING_NOVEL":
                    tier = 1
                elif mdv == "STABLE_BINDER":
                    tier = 2
                else:
                    tier = 3
                sc = float(p.get("consensus_kcal") if p.get("consensus_kcal") is not None else (p.get("score_kcal") if p.get("score_kcal") is not None else 0.0))
                t_cands.append((tier, ph_rank, sc, {
                    "id": pid,
                    "target_id": tid,
                    "target_name": tname,
                    "mol_id": str(p.get("mol_id") or pid),
                    "name": str(p.get("name") or pid),
                    "smiles": smi,
                    "source": src,
                    "phase": ph,
                    "vina_kcal": sc,
                    "md_verdict": mdv or None,
                    "audit_verdict": av or None,
                }))
            t_cands.sort(key=lambda x: (x[0], x[1], x[2]))
            for tier, ph_rank, sc, item in t_cands[:6]:
                seen_ids.add(item["id"])
                pool.append((tier + 1, ph_rank, sc, item))

    pool.sort(key=lambda x: (x[0], x[1], x[2]))
    selected = [x[3] for x in pool[:24]]

    updated = 0
    out_items: list[dict[str, Any]] = []
    pending_dock_meta: list[dict[str, Any]] = []
    dock_tasks: list[tuple[str, str, dict, str, str, int]] = []

    for item in selected:
        pid = item["id"]
        cur = cached_by_id.get(pid)
        if not force and cur and cur.get("smiles") == item["smiles"] and cur.get("vinardo_kcal") is not None:
            cur["md_verdict"] = item.get("md_verdict") or cur.get("md_verdict")
            cur["audit_verdict"] = item.get("audit_verdict") or cur.get("audit_verdict")
            cur["phase"] = item.get("phase") or cur.get("phase") or ""
            out_items.append(cur)
            continue

        mol = Chem.MolFromSmiles(item["smiles"])
        if mol is None:
            continue
        ph74_smi, _, _ = dominant_ph74_smiles(item["smiles"])
        wlogp = round(float(Crippen.MolLogP(mol)), 2)
        n_heavy = max(1, mol.GetNumHeavyAtoms())
        pub = _pubchem_lookup_smiles(item["smiles"])

        tid = item["target_id"]
        t_json = TARGETS_DIR / tid / "target.json"
        need_vina = "yes" if item.get("vina_kcal") is None else "no"
        if t_json.exists():
            meta = json.loads(t_json.read_text(encoding="utf-8"))
            c0 = (meta.get("conformations") or [None])[0]
            if c0:
                dmol = Chem.MolFromSmiles(ph74_smi) or mol
                lig_pdbqt, _ = prepare_ligand_pdbqt(dmol, seed=42)
                if lig_pdbqt:
                    dock_tasks.append((pid, str(c0["receptor_pdbqt"]), c0["box"], lig_pdbqt, need_vina, 6))

        pending_dock_meta.append({
            "item": item,
            "pub": pub,
            "wlogp": wlogp,
            "n_heavy": n_heavy,
        })

    dock_map: dict[str, dict[str, Any]] = {}
    if dock_tasks:
        if workers > 1 and len(dock_tasks) > 1:
            with ProcessPoolExecutor(max_workers=min(workers, len(dock_tasks))) as pool_exec:
                for fut in as_completed([pool_exec.submit(_dock_dual_pair, t) for t in dock_tasks]):
                    r = fut.result()
                    dock_map[r["id"]] = r
        else:
            for t in dock_tasks:
                r = _dock_dual_pair(t)
                dock_map[r["id"]] = r

    for pm in pending_dock_meta:
        item = pm["item"]
        pid = item["id"]
        pub = pm["pub"]
        dr = dock_map.get(pid) or {}
        eff_vina = item.get("vina_kcal") if item.get("vina_kcal") is not None else dr.get("vina_kcal")
        vinardo_sc = dr.get("vinardo_kcal")
        dual_c = round(0.5 * (float(eff_vina) + float(vinardo_sc)), 2) if (eff_vina is not None and vinardo_sc is not None) else None
        le = round(-float(eff_vina) / pm["n_heavy"], 3) if eff_vina is not None else None
        lle = round(((-float(eff_vina)) / 1.364) - pm["wlogp"], 2) if eff_vina is not None else None
        entry = {
            "id": pid,
            "target_id": item["target_id"],
            "target_name": item["target_name"],
            "mol_id": item["mol_id"],
            "name": item["name"],
            "smiles": item["smiles"],
            "source": item["source"],
            "phase": item.get("phase") or "",
            "md_verdict": item.get("md_verdict"),
            "audit_verdict": item.get("audit_verdict"),
            "pubchem_cid": pub.get("pubchem_cid") or 0,
            "cas": pub.get("cas") or "",
            "in_stock": bool(pub.get("has_vendors") and (pub.get("pubchem_cid") or 0) > 0),
            "vendor_count": int(pub.get("vendor_count") or 0),
            "top_vendors": pub.get("top_vendors") or [],
            "vendors_url": pub.get("vendors_url") or "",
            "vina_kcal": round(float(eff_vina), 3) if eff_vina is not None else None,
            "vinardo_kcal": vinardo_sc,
            "dual_consensus_kcal": dual_c,
            "le": le,
            "lle": lle,
        }
        out_items.append(entry)
        updated += 1

    out_items.sort(key=lambda x: (
        0 if x.get("in_stock") else 1,
        0 if x.get("md_verdict") == "STABLE_EXPLICIT" else (1 if x.get("audit_verdict") == "PROMISING_NOVEL" else (2 if x.get("md_verdict") == "STABLE_BINDER" else 3)),
        _catalog_phase_rank(x.get("phase")),
        float(x.get("dual_consensus_kcal") if x.get("dual_consensus_kcal") is not None else 0.0),
    ))
    catalog_payload = {
        "schema_version": SCHEMA_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_checked": len(out_items),
        "in_stock_count": sum(1 for x in out_items if x.get("in_stock")),
        "items": out_items,
    }
    PURCHASABLE_PATH.write_text(json.dumps(catalog_payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return updated


def enrich_finalists(force: bool = False, workers: int = 4, exhaustiveness: int = 8) -> int:
    """Enrich all finalists with ADMET, off-target Vina counter-docking, retrosynthesis, Vinardo, sourcing & SAR."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    existing: dict[str, dict[str, Any]] = {}
    if ENRICHMENT_PATH.exists():
        try:
            existing = json.loads(ENRICHMENT_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    finalists = collect_finalists()
    todo: list[dict[str, str]] = []
    for f in finalists:
        cur = existing.get(f["id"]) or {}
        if force or cur.get("schema_version") != SCHEMA_VERSION:
            todo.append(f)
            continue
        sel = cur.get("selectivity") or {}
        adm = cur.get("admet") or {}
        sc = cur.get("scoring") or {}
        sar = cur.get("sar_panel") or {}
        ph74_expected, chg_expected, _ = dominant_ph74_smiles(f["smiles"])
        if (
            sel.get("on_target_kcal") is None
            or adm.get("formal_charge") != chg_expected
            or adm.get("ph74_smiles") != ph74_expected
            or sc.get("vinardo_kcal") is None
            or not isinstance(sar.get("analogs"), list)
        ):
            todo.append(f)
            continue
        if not (adm.get("chembl_radar") or {}).get("ok"):
            adm["chembl_radar"] = chembl_similarity_radar(f["smiles"], cutoff=70)
            cur["admet"] = adm
            existing[f["id"]] = cur
            ENRICHMENT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    updated = 0
    if todo:
        offtarget_metas = ensure_offtarget_receptors()
        for f in todo:
            fid = f["id"]
            cur = existing.get(fid) or {}
            ph74_expected, chg_expected, _ = dominant_ph74_smiles(f["smiles"])

            # Reuse expensive ADMET/ChEMBL + 9-target counter-docking if already valid
            cur_adm = cur.get("admet") or {}
            cur_sel = cur.get("selectivity") or {}
            reuse_admet = (
                not force
                and cur_adm.get("ph74_smiles") == ph74_expected
                and cur_adm.get("formal_charge") == chg_expected
                and (cur_adm.get("chembl_radar") or {}).get("ok")
            )
            reuse_sel = (
                not force
                and reuse_admet
                and cur_sel.get("on_target_kcal") is not None
            )

            admet = cur_adm if reuse_admet else compute_admet_full(f["smiles"])
            selectivity = (
                cur_sel
                if reuse_sel
                else compute_selectivity_panel(
                    on_target_id=f["target_id"],
                    ph74_smiles=admet["ph74_smiles"],
                    offtarget_metas=offtarget_metas,
                    workers=workers,
                    exhaustiveness=exhaustiveness,
                )
            )
            retro = compute_retrosynthesis(f["smiles"])
            sourcing = _sourcing_from_retro(retro)
            scoring = compute_dual_scoring(
                target_id=f["target_id"],
                smiles=f["smiles"],
                ph74_smiles=admet["ph74_smiles"],
                wlogp=float(admet.get("wlogp") or 0.0),
                vina_kcal=selectivity.get("on_target_kcal"),
            )
            sar_panel = compute_sar_panel(
                target_id=f["target_id"],
                lead_smiles=f["smiles"],
                lead_vina_kcal=scoring.get("vina_kcal"),
                max_analogs=4,
                workers=workers,
            )
            existing[fid] = {
                "id": fid,
                "target_id": f["target_id"],
                "mol_id": f["mol_id"],
                "name": f["name"],
                "smiles": f["smiles"],
                "schema_version": SCHEMA_VERSION,
                "enriched_at_utc": datetime.now(timezone.utc).isoformat(),
                "admet": admet,
                "selectivity": selectivity,
                "retrosynthesis": retro,
                "sourcing": sourcing,
                "scoring": scoring,
                "sar_panel": sar_panel,
            }
            ENRICHMENT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
            updated += 1
            print(
                f"[enrich] {fid} | SA={admet['sa_score']} vina={scoring.get('vina_kcal')} "
                f"vinardo={scoring.get('vinardo_kcal')} LE={scoring.get('le')} "
                f"in_stock={sourcing['in_stock']} CAS={sourcing['cas'] or '-'} "
                f"sar_analogs={len(sar_panel.get('analogs', []))}",
                flush=True,
            )

        ENRICHMENT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    cat_updated = build_purchasable_catalog(workers=workers, force=force)
    return updated + cat_updated


def main() -> None:
    parser = argparse.ArgumentParser(description="CPU/CI finalist enrichment (ADMET, off-target Vina, retrosynthesis).")
    parser.add_argument("--force", action="store_true", help="Recompute even if cached at current schema_version.")
    parser.add_argument("--workers", type=int, default=4, help="Parallel Vina off-target workers (default: 4).")
    parser.add_argument("--exhaustiveness", type=int, default=8, help="Vina exhaustiveness (default: 8).")
    args = parser.parse_args()
    n = enrich_finalists(force=args.force, workers=args.workers, exhaustiveness=args.exhaustiveness)
    print(json.dumps({"enriched_count": n, "path": str(ENRICHMENT_PATH)}, indent=2))


if __name__ == "__main__":
    main()

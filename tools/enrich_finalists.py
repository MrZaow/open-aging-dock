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
from urllib.parse import quote

import gemmi
import numpy as np
import requests
from rdkit import Chem, RDConfig
from rdkit.Chem import AllChem, Crippen, Descriptors, FilterCatalog, QED, rdMolDescriptors

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(Path(RDConfig.RDContribDir) / "SA_Score"))

import sascorer  # type: ignore  # noqa: E402
from dock_core import prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock  # noqa: E402
from prepare_targets import add_polar_hydrogens_pdb, pdb_lines_to_pdbqt  # noqa: E402
from pre_wetlab_3a import _boiled_egg_metrics, _catalog_alerts, chembl_similarity_radar  # noqa: E402

SCHEMA_VERSION = 1
TARGETS_DIR = ROOT_DIR / "targets"
OFFTARGETS_DIR = TARGETS_DIR / "_offtargets"
SUBMISSIONS_DIR = ROOT_DIR / "submissions"
STATE_DIR = ROOT_DIR / "state"
ENRICHMENT_PATH = STATE_DIR / "finalist_enrichment.json"
GPU_MD_PATH = STATE_DIR / "gpu_md_results.json"
DATA_JSON_PATH = ROOT_DIR / "docs" / "data.json"
VINA_EXE = resolve_vina_exe(ROOT_DIR)

CORE_FINALISTS: list[dict[str, str]] = [
    {
        "id": "15pgdh_BROAD_02565",
        "target_id": "15pgdh",
        "mol_id": "BROAD_02565",
        "name": "losmapimod",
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


def _pubchem_lookup_smiles(smiles: str) -> dict[str, Any]:
    """Query PubChem PUG-REST & PUG-View Chemical Vendors for a SMILES building block."""
    enc = quote(smiles, safe="")
    out: dict[str, Any] = {
        "smiles": smiles,
        "pubchem_cid": 0,
        "inchikey": "",
        "iupac_name": "",
        "has_vendors": False,
        "vendors_url": "",
    }
    try:
        r = requests.get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{enc}/cids/JSON",
            timeout=12,
        )
        if r.status_code != 200:
            return out
        cids = ((r.json() or {}).get("IdentifierList") or {}).get("CID") or []
        cid = int(cids[0]) if cids and int(cids[0]) > 0 else 0
        if cid <= 0:
            return out
        out["pubchem_cid"] = cid
        out["vendors_url"] = f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}#section=Chemical-Vendors"

        pr = requests.get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/InChIKey,IUPACName/JSON",
            timeout=12,
        )
        if pr.status_code == 200:
            props = ((pr.json() or {}).get("PropertyTable") or {}).get("Properties") or []
            if props:
                out["inchikey"] = str(props[0].get("InChIKey") or "")
                out["iupac_name"] = str(props[0].get("IUPACName") or "")

        vr = requests.get(
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON?heading=Chemical+Vendors",
            timeout=12,
        )
        if vr.status_code == 200:
            secs = ((vr.json() or {}).get("Record") or {}).get("Section") or []
            out["has_vendors"] = bool(secs)
    except Exception:
        pass
    return out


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
        "n_blocks_found_pubchem": n_in_stock,
        "building_blocks": [bb0, bb1],
    }


def enrich_finalists(force: bool = False, workers: int = 4, exhaustiveness: int = 8) -> int:
    """Enrich all finalists with ADMET, off-target Vina counter-docking, and retrosynthesis."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    existing: dict[str, dict[str, Any]] = {}
    if ENRICHMENT_PATH.exists():
        try:
            existing = json.loads(ENRICHMENT_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    finalists = collect_finalists()
    todo = []
    for f in finalists:
        cur = existing.get(f["id"]) or {}
        if force or cur.get("schema_version") != SCHEMA_VERSION:
            todo.append(f)
            continue
        sel = cur.get("selectivity") or {}
        adm = cur.get("admet") or {}
        ph74_expected, chg_expected, _ = dominant_ph74_smiles(f["smiles"])
        if sel.get("on_target_kcal") is None or adm.get("formal_charge") != chg_expected or adm.get("ph74_smiles") != ph74_expected:
            todo.append(f)
            continue
        if not (adm.get("chembl_radar") or {}).get("ok"):
            # Refresh ChEMBL radar only if transient network timeout occurred
            adm["chembl_radar"] = chembl_similarity_radar(f["smiles"], cutoff=70)
            cur["admet"] = adm
            existing[f["id"]] = cur
            ENRICHMENT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    if not todo:
        return 0

    offtarget_metas = ensure_offtarget_receptors()
    updated = 0
    for f in todo:
        fid = f["id"]
        admet = compute_admet_full(f["smiles"])
        selectivity = compute_selectivity_panel(
            on_target_id=f["target_id"],
            ph74_smiles=admet["ph74_smiles"],
            offtarget_metas=offtarget_metas,
            workers=workers,
            exhaustiveness=exhaustiveness,
        )
        retro = compute_retrosynthesis(f["smiles"])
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
        }
        updated += 1
        print(
            f"[enrich] {fid} | SA={admet['sa_score']} hERG={admet['herg_risk']} "
            f"CYP={admet['cyp_risk']} delta_off={selectivity['selectivity_delta_kcal']} kcal/mol "
            f"retro={retro['status']}",
            flush=True,
        )

    ENRICHMENT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    return updated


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

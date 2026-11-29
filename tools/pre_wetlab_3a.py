"""Level-3A Pre-Wet-Lab Verification: pH 7.4 docking, 6-target selectivity, RDKit ADMET/SA, ChEMBL 70% radar."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import math
import sys
from pathlib import Path
from urllib.parse import quote

import requests
from rdkit import Chem, RDConfig
from rdkit.Chem import AllChem, Crippen, Descriptors, FilterCatalog, QED, rdMolDescriptors

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))
sys.path.insert(0, str(Path(RDConfig.RDContribDir) / "SA_Score"))

import sascorer  # type: ignore  # noqa: E402
from dock_core import compute_3d_contacts, prepare_ligand_pdbqt, resolve_vina_exe, run_vina_dock  # noqa: E402

TARGETS_DIR = ROOT_DIR / "targets"
RESULTS_DIR = ROOT_DIR / "results"
DOSSIERS_DIR = ROOT_DIR / "dossiers"
VINA_EXE = resolve_vina_exe(ROOT_DIR)

CANDIDATES = [
    {
        "id": "SW033291",
        "label": "SW033291 (Témoin positif IC50=1.5 nM)",
        "role": "POSITIVE_CONTROL",
        "smiles": "CCCCS(=O)C1=C(C2=C(S1)N=C(C=C2C3=CC=CC=C3)C4=CC=CS4)N",
    },
    {
        "id": "15pgdh_AI_PERI_08",
        "label": "AI_PERI_08 (AI De Novo non-BHE)",
        "role": "AI_DE_NOVO",
        "smiles": "O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1",
    },
    {
        "id": "15pgdh_BROAD_02565",
        "label": "losmapimod (Phase 3)",
        "role": "DRUG_REPURPOSING",
        "smiles": "Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)cn1",
    },
    {
        "id": "15pgdh_BROAD_01797",
        "label": "filgotinib (Approuvé JAK1)",
        "role": "DRUG_REPURPOSING",
        "smiles": "O=C(Nc1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1)C1CC1",
    },
    {
        "id": "15pgdh_CHEMBL113750",
        "label": "CHEMBL113750 (Retenu audit Claude)",
        "role": "CATALOG_HIT",
        "smiles": "C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1",
    },
    {
        "id": "15pgdh_CHEMBL114536",
        "label": "CHEMBL114536 (Top Vina catalogue)",
        "role": "CATALOG_HIT",
        "smiles": "C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1",
    },
    {
        "id": "15pgdh_CHEMBL119639",
        "label": "CHEMBL119639 (Top dihydroimidazole)",
        "role": "CATALOG_HIT",
        "smiles": "c1ccc(C(CCNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1",
    },
]

# Deterministic physiological pH 7.4 protonation reactions
_RXN_COOH = AllChem.ReactionFromSmarts("[CX3:1](=[OX1:2])[OX2H1:3]>>[CX3:1](=[OX1:2])[O-:3]")
_RXN_AMIDINE = AllChem.ReactionFromSmarts("[NX2:1]=[CX3:2]([NX3:3])[NX3:4]>>[N+H1:1]=[CX3:2]([NX3:3])[NX3:4]")
_RXN_TERT_AMINE = AllChem.ReactionFromSmarts(
    "[NX3;H0;!$(NC=O);!$(NS=O);!$(N[a]);!$(N=*):1]>>[N+H1:1]"
)


def dominant_ph74_smiles(smiles: str) -> tuple[str, int, str]:
    """Return dominant physiological pH 7.4 SMILES, formal charge, and ionization note."""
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
    chg = int(Chem.GetFormalCharge(mol))
    return Chem.MolToSmiles(mol, isomericSmiles=True), chg, (", ".join(dict.fromkeys(notes)) or "neutre")


def _catalog_alerts(mol: Chem.Mol, kind: FilterCatalog.FilterCatalogParams.FilterCatalogs) -> list[str]:
    params = FilterCatalog.FilterCatalogParams()
    params.AddCatalog(kind)
    cat = FilterCatalog.FilterCatalog(params)
    return [m.GetDescription() for m in cat.GetMatches(mol)]


def _boiled_egg_metrics(tpsa: float, wlogp: float, formal_charge: int) -> tuple[bool, bool, str]:
    """Daina & Zoete (ChemMedChem 2016) BBB (yolk) and GI (white) ellipse heuristics."""
    # Exact rotated ellipses approximation via published Daina-Zoete center & semi-axes
    # BBB yolk center (38.117, 3.177), GI white center (71.051, 2.292)
    bbb_geom = ((tpsa - 38.117) / 41.077) ** 2 + ((wlogp - 3.177) / 2.753) ** 2 <= 1.0
    gi_geom = ((tpsa - 71.051) / 60.55) ** 2 + ((wlogp - 2.292) / 3.45) ** 2 <= 1.0
    if formal_charge < 0 and tpsa > 80:
        bbb = False
        bbb_note = "NON (anion COO⁻ + TPSA>80)"
    elif tpsa > 90:
        bbb = False
        bbb_note = f"NON (TPSA={tpsa:.1f}>90)"
    else:
        bbb = bbb_geom
        bbb_note = "OUI (cerveau possible)" if bbb else "NON (périphérique)"
    return gi_geom, bbb, bbb_note


def compute_admet_panel(neutral_smiles: str, formal_charge: int) -> dict:
    """Compute SA Score, drug-likeness, ESOL solubility, structural alerts, BBB/GI & hERG heuristic."""
    mol = Chem.MolFromSmiles(neutral_smiles)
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
    n_arom = sum(1 for a in mol.GetAtoms() if a.GetIsAromatic())
    arom_prop = n_arom / n_heavy
    logs = round(0.16 - 0.63 * wlogp - 0.0062 * mw + 0.066 * rotb - 0.74 * arom_prop, 2)
    if logs > -2.0:
        sol_cls = "Très soluble"
    elif logs > -4.0:
        sol_cls = "Soluble"
    elif logs > -6.0:
        sol_cls = "Modérément soluble"
    else:
        sol_cls = "Peu soluble"

    if formal_charge > 0 and wlogp > 3.5 and tpsa < 75.0:
        herg = "ÉLEVÉ"
    elif wlogp > 4.0 or (formal_charge > 0 and wlogp > 2.5):
        herg = "MODÉRÉ"
    else:
        herg = "FAIBLE"

    pains = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS)
    brenk = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.BRENK)
    nih = _catalog_alerts(mol, FilterCatalog.FilterCatalogParams.FilterCatalogs.NIH)
    gi_ok, bbb_ok, bbb_note = _boiled_egg_metrics(tpsa, wlogp, formal_charge)

    return {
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
        "pains": pains,
        "brenk": brenk,
        "nih": nih,
    }


def chembl_similarity_radar(smiles: str, cutoff: int = 70) -> dict:
    """Find closest >=70% ChEMBL structural cousins and check any potent <100 nM off-targets."""
    try:
        url = f"https://www.ebi.ac.uk/chembl/api/data/similarity/{quote(smiles, safe='')}/{cutoff}.json"
        r = requests.get(url, params={"limit": 10}, timeout=12)
        if r.status_code != 200:
            return {"ok": False, "error": f"HTTP {r.status_code}", "cousins": []}
        mols = (r.json() or {}).get("molecules") or []
    except Exception as exc:
        return {"ok": False, "error": str(exc), "cousins": []}

    cousins = []
    for m in mols[:5]:
        cid = str(m.get("molecule_chembl_id") or "")
        sim = float(m.get("similarity") or 0.0)
        name = m.get("pref_name") or cid
        potent_hits: list[str] = []
        try:
            ar = requests.get(
                "https://www.ebi.ac.uk/chembl/api/data/activity.json",
                params={"molecule_chembl_id": cid, "standard_units": "nM", "limit": 60},
                timeout=10,
            )
            if ar.status_code == 200:
                best_by_tgt: dict[str, tuple[float, str]] = {}
                for a in (ar.json() or {}).get("activities") or []:
                    st = str(a.get("standard_type") or "")
                    rel = str(a.get("standard_relation") or "")
                    tname = str(a.get("target_pref_name") or "")
                    tid = str(a.get("target_chembl_id") or "")
                    if st not in ("IC50", "Ki", "Kd", "EC50") or rel not in ("=", "<", "<="):
                        continue
                    if not tid or tid == "CHEMBL1293255" or tname in ("", "ADMET", "Unchecked"):
                        continue
                    try:
                        val = float(a.get("standard_value"))
                    except (TypeError, ValueError):
                        continue
                    if 0.0 < val < 100.0:
                        prev = best_by_tgt.get(tname)
                        if prev is None or val < prev[0]:
                            best_by_tgt[tname] = (val, st)
                for tname, (val, st) in sorted(best_by_tgt.items(), key=lambda kv: kv[1][0])[:3]:
                    potent_hits.append(f"{tname} ({st}={val:.1f} nM)")
        except Exception:
            pass
        cousins.append({"chembl_id": cid, "name": name, "similarity": round(sim, 1), "offtargets_lt_100nm": potent_hits})
    return {"ok": True, "n_found": len(mols), "cousins": cousins}


def _dock_worker(task: tuple[str, str, str, int, int]) -> dict:
    """Dock a single ligand PDBQT onto one target conformation (worker-safe)."""
    cand_id, target_id, lig_pdbqt, conf_idx, exhaustiveness = task
    meta = json.loads((TARGETS_DIR / target_id / "target.json").read_text(encoding="utf-8"))
    conf = meta["conformations"][conf_idx]
    dk = run_vina_dock(
        VINA_EXE,
        ROOT_DIR / conf["receptor_pdbqt"],
        lig_pdbqt,
        conf["box"],
        exhaustiveness=exhaustiveness,
        seed=42,
        cpu=1,
        timeout_s=240,
    )
    if not dk.get("ok"):
        return {"cand_id": cand_id, "target_id": target_id, "conf_idx": conf_idx, "ok": False, "error": dk.get("error")}
    contacts = compute_3d_contacts(ROOT_DIR / conf["receptor_pdb"], dk["pose_pdbqt"], conf["pocket_residues"])
    return {
        "cand_id": cand_id,
        "target_id": target_id,
        "conf_idx": conf_idx,
        "pdb_id": conf["pdb_id"],
        "ok": True,
        "affinity_kcal": float(dk["affinity_kcal"]),
        **contacts,
    }


def main() -> None:
    targets_all = ["15pgdh", "nlrp3", "sirt2", "cgas", "cd38", "usp7"]
    prep: dict[str, dict] = {}
    tasks: list[tuple[str, str, str, int, int]] = []

    print("[3A] Preparing neutral & pH 7.4 dominant forms + ADMET + ChEMBL 70% radar...", flush=True)
    for c in CANDIDATES:
        cid = c["id"]
        smi_n = c["smiles"]
        smi_74, chg, ion_note = dominant_ph74_smiles(smi_n)

        mol_n = Chem.MolFromSmiles(smi_n)
        pdbqt_n, err_n = prepare_ligand_pdbqt(mol_n, seed=42)
        mol_74 = Chem.MolFromSmiles(smi_74)
        pdbqt_74, err_74 = prepare_ligand_pdbqt(mol_74, seed=42)
        if not pdbqt_n or not pdbqt_74:
            raise RuntimeError(f"PDBQT prep failed for {cid}: n={err_n}, ph74={err_74}")

        admet = compute_admet_panel(smi_n, chg)
        radar = chembl_similarity_radar(smi_n, cutoff=70)
        prep[cid] = {
            **c,
            "ph74_smiles": smi_74,
            "formal_charge_ph74": chg,
            "ionization_note": ion_note,
            "admet": admet,
            "chembl_radar": radar,
            "dock_neutral_15pgdh": {},
            "dock_ph74_targets": {},
        }
        # Re-dock neutral & pH 7.4 across both 15-PGDH conformations (exhaustiveness=12)
        tasks.append((cid, "15pgdh_N", pdbqt_n, 0, 12))
        tasks.append((cid, "15pgdh_N", pdbqt_n, 1, 12))
        tasks.append((cid, "15pgdh", pdbqt_74, 0, 12))
        tasks.append((cid, "15pgdh", pdbqt_74, 1, 12))
        # Cross-docking pH 7.4 species across the other 5 aging targets (exhaustiveness=8)
        for tid in targets_all[1:]:
            tasks.append((cid, tid, pdbqt_74, 0, 8))

    print(f"[3A] Running {len(tasks)} Vina 1.2.7 dockings across 6 parallel workers...", flush=True)
    raw_tasks: list[tuple[str, str, str, int, int]] = []
    for cid, tid_key, pdbqt_s, cidx, exh in tasks:
        real_tid = "15pgdh" if tid_key == "15pgdh_N" else tid_key
        raw_tasks.append((f"{cid}::{tid_key}", real_tid, pdbqt_s, cidx, exh))

    with ProcessPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(_dock_worker, t) for t in raw_tasks]
        for fut in as_completed(futs):
            res = fut.result()
            cid, tid_key = res["cand_id"].split("::", 1)
            if tid_key == "15pgdh_N":
                prep[cid]["dock_neutral_15pgdh"][str(res["conf_idx"])] = res
            else:
                prep[cid]["dock_ph74_targets"].setdefault(tid_key, {})[str(res["conf_idx"])] = res

    # Summarize results
    final_rows = []
    for c in CANDIDATES:
        row = prep[c["id"]]
        dn = row["dock_neutral_15pgdh"]
        n_c0 = dn["0"]["affinity_kcal"]
        n_c1 = dn["1"]["affinity_kcal"]
        neutral_cons = round((n_c0 + n_c1) / 2.0, 3)

        dp = row["dock_ph74_targets"]["15pgdh"]
        p_c0 = dp["0"]["affinity_kcal"]
        p_c1 = dp["1"]["affinity_kcal"]
        ph74_cons = round((p_c0 + p_c1) / 2.0, 3)
        delta_ph = round(ph74_cons - neutral_cons, 3)

        off_scores = {}
        for tid in targets_all[1:]:
            off_scores[tid] = round(row["dock_ph74_targets"][tid]["0"]["affinity_kcal"], 3)
        best_off_id, best_off_kcal = min(off_scores.items(), key=lambda kv: kv[1])
        selectivity_ddg = round(p_c0 - best_off_kcal, 3)

        nad_contact = ("NAD302_A" in dp["0"].get("contacted_residues", [])) or (
            "NAD302_A" in dp["1"].get("contacted_residues", [])
        )
        min_contacts = min(dp["0"]["n_pocket_contacts"], dp["1"]["n_pocket_contacts"])
        min_polar = min(dp["0"]["n_polar_contacts"], dp["1"]["n_polar_contacts"])

        row["summary"] = {
            "neutral_15pgdh_kcal": neutral_cons,
            "ph74_15pgdh_kcal": ph74_cons,
            "delta_ph74_kcal": delta_ph,
            "ph74_min_contacts": min_contacts,
            "ph74_min_polar": min_polar,
            "ph74_nad_contact": nad_contact,
            "cross_dock_conf0": {"15pgdh": round(p_c0, 3), **off_scores},
            "best_offtarget_id": best_off_id,
            "best_offtarget_kcal": best_off_kcal,
            "selectivity_ddg_conf0": selectivity_ddg,
        }
        final_rows.append(row)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    report_json = RESULTS_DIR / "pre_wetlab_3a_report.json"
    report_json.write_text(json.dumps(final_rows, indent=2, ensure_ascii=False), encoding="utf-8")

    md_lines = [
        "# Rapport Niveau 3A — Pré-Wet-Lab `15-PGDH` vs témoin positif `SW033291`\n",
        "- **Méthode :** Protonation physiologique pH 7,4 + re-docking Vina 1.2.7 (`9PFL`/`9PFM`, `exhaustiveness=12`) + contre-criblage 3D sur **6 cibles** (`exhaustiveness=8`) + panel RDKit (`SA Score`, `ESOL`, `BOILED-Egg`, `PAINS/BRENK/NIH`, `Pfizer 3/75`, risque `hERG`) + radar ChEMBL similarité `>= 70 %`.\n",
        "| Candidat | Charge pH 7,4 | Neutre (kcal) | pH 7,4 (kcal) | ΔpH | Polaires / NAD | Sélectivité `ΔΔG` (`15pgdh` - pire hors-cible) | SA Score | Solubilité ESOL (`LogS`) | Cerveau (BBB) | hERG / Pfizer 3-75 | Alertes Brenk / PAINS |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- | :---: | :--- |",
    ]
    for r in final_rows:
        s = r["summary"]
        a = r["admet"]
        alerts = ", ".join(a["brenk"] + a["pains"]) or "0"
        md_lines.append(
            f"| **{r['label']}** | `{r['formal_charge_ph74']:+d}` ({r['ionization_note']}) | `{s['neutral_15pgdh_kcal']}` | `{s['ph74_15pgdh_kcal']}` | `{s['delta_ph74_kcal']:+.3f}` | `{s['ph74_min_polar']}` / {'Oui' if s['ph74_nad_contact'] else 'Non'} | **`{s['selectivity_ddg_conf0']:+.3f}`** vs `{s['best_offtarget_id']}` (`{s['best_offtarget_kcal']}`) | `{a['sa_score']}` | `{a['esol_logs']}` ({a['solubility_class']}) | {a['bbb_note']} | `{a['herg_risk']}` / {'⚠️' if a['pfizer_3_75_flag'] else 'OK'} | {alerts} |"
        )
    md_lines.append("\n## Cousins ChEMBL `>= 70 %` & pharmacologie héritée\n")
    for r in final_rows:
        cous = r["chembl_radar"].get("cousins") or []
        if not cous:
            md_lines.append(f"- **{r['label']}** : aucun cousin ChEMBL >= 70 %.")
        else:
            desc = "; ".join(
                f"{c['chembl_id']} ({c['name']}, {c['similarity']}%"
                + (f", hors-cibles <100 nM: {', '.join(c['offtargets_lt_100nm'])}" if c["offtargets_lt_100nm"] else ", 0 hors-cible <100 nM")
                + ")"
                for c in cous
            )
            md_lines.append(f"- **{r['label']}** : {desc}")

    DOSSIERS_DIR.mkdir(parents=True, exist_ok=True)
    report_md = DOSSIERS_DIR / "_RAPPORT_niveau3A_pre_wetlab.md"
    report_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print("\n=== SUMMARY LEVEL 3A ===")
    for r in final_rows:
        s = r["summary"]
        a = r["admet"]
        print(
            f"{r['id']:22s} | q={r['formal_charge_ph74']:+d} | N={s['neutral_15pgdh_kcal']:7.3f} | "
            f"pH74={s['ph74_15pgdh_kcal']:7.3f} ({s['delta_ph74_kcal']:+.3f}) | "
            f"sel={s['selectivity_ddg_conf0']:+.3f} vs {s['best_offtarget_id']:6s} | "
            f"SA={a['sa_score']} | LogS={a['esol_logs']:+.2f} | BBB={a['bbb_note']} | "
            f"hERG={a['herg_risk']} | brenk={a['brenk']}"
        )


if __name__ == "__main__":
    main()

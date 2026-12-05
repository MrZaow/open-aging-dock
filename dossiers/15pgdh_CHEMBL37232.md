# Scientific Audit Dossier: 15pgdh_CHEMBL37232 (CHEMBL37232)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL37232` (`N-(5-tetrazolyl)-4-methyl-6-(4-acetylaminophenyl)-2-pyridinecarboxamide`) | PubChem `CID 20537508`  
**InChIKey:** `YEVFMBKWQBUNKM-UHFFFAOYSA-N`  
**Canonical SMILES:** `CC(=O)Nc1ccc(-c2cc(C)cc(C(=O)Nc3nn[nH]n3)n2)cc1`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL37232` is an attractive, peripherally restricted 15-PGDH candidate (`consensus_kcal = -10.544`, `5` polar contacts including `NAD302_A`, `STABLE_BINDER` `2.314 A`, `max_tanimoto = 0.175`, **`0` ChEMBL structural alerts**, `alogp = 1.78`, `TPSA = 125.55 A2`). However, ChEMBL contains **0 nM biochemical assays**—only 4 historical 1983 rat passive cutaneous anaphylaxis (PCA) rows (`32%` inhibition at `3 mg/kg` p.o., not statistically significant, PMID `6137568`)—and zero hERG, CYP, or 15-PGDH enzyme measurements. Because absence of nM data prevents confirming selectivity, assigned **UNCERTAIN_NEEDS_DATA** (high-priority test candidate).

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C16H15N7O2`, `337.34 Da` (`alogp = 1.78`, `XLogP = 1.1`, `TPSA = 125.55 A2` — non-BBB-penetrant tetrazole carboxamide, `HBD = 3`, `HBA = 6`, `rtb = 4`, `QED = 0.6661`, `0` Ro5 violations).
- **Structural Alerts:** `0` alerts.

## 3. Verified Pharmacology & Cousins (`CHEMBL1122378`, PMID `6137568`)
- **Rat PCA in vivo:** `32.0%` inhibition at `3.0 mg/kg` p.o. (non-significant; `0.3`, `1`, `10 mg/kg` rows lack numerical values).
- **Cousins (>=70% sim):** `CHEMBL22621` (`82%`), `CHEMBL37069` (`81.3%`) — all from the same 1983 antiallergic series with rat PCA `%` data only (`0` nM receptor assays).

## 4. 15-PGDH Docking & MD
- **Docking:** `-10.544 kcal/mol` (`-10.793` / `-10.295`), `12` contacts, **`5` polar** (`GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A`); MD `2.314 A` (`-26.34 kcal/mol`).

## 5. Recommended Next Experiments
1. Priority human recombinant 15-PGDH enzymatic IC50 & NAD+ competition assay.
2. Standard off-target panel (COX-1/2, 5-LOX, mast-cell/histamine targets, hERG, CYP450).
3. Caco-2 permeability & plasma stability.
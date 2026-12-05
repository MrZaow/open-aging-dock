# Scientific Audit Dossier: nlrp3_CHEMBL60165 (CHEMBL60165)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL60165` | PubChem `CID 44304131`  
**InChIKey:** `PNMIMCVHZJJGBT-UHFFFAOYSA-N`  
**Canonical SMILES:** `O=C(NC1=NN=CC1)C1C(=O)N2c3ccccc3Cc3cccc1c32`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL60165` achieves `-9.813 kcal/mol` ensemble consensus on NLRP3 (`STABLE_BINDER`, `1.37 A` MD RMSD, `-27.95 kcal/mol`), high drug-likeness (`QED = 0.8146`, `alogp = 2.26`, `MW = 330.35`), and novelty (`max_tanimoto = 0.1646`). However, ChEMBL contains only **2** historical 1990 measurements (`COX IC50 = 6,200 nM`, `5-LOX IC50 = 20,000 nM`, PMID `2113951`), `0` >=70% cousins, `2` structural alerts (`Dundee: beta-keto/anhydride id=72`, `MLSMR: Dye 11 id=1052`), and `0` hERG, CYP, or NLRP3 biochemical data. Assigned **UNCERTAIN_NEEDS_DATA**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C19H14N4O2`, `330.35 Da`
- **Lipophilicity / Polarity:** `alogp = 2.26`, `TPSA = 74.13 A2`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 1`, `QED = 0.8146`, `0` Ro5 violations
- **Structural Alerts:** `Dundee: beta-keto/anhydride (id=72)`, `MLSMR: Dye 11 (id=1052)`.

## 3. Verified Pharmacology & Data Gaps (`CHEMBL1125134`, PMID `2113951`)
- **Cyclooxygenase (`CHEMBL2095157`):** `IC50 = 6,200 nM` (`pChEMBL = 5.21`, RBL-1 cells).
- **5-Lipoxygenase (`CHEMBL312`):** `IC50 = 20,000 nM` (`pChEMBL = 4.70`, RBL-1 cells).
- **Safety / Selectivity Gaps:** `0` >=70% ChEMBL analogs, `0` hERG/CYP/cytotoxicity/NLRP3 records; weak COX/5-LOX inhibition could confound cellular anti-inflammatory assays at micromolar concentrations.

## 4. NLRP3 Docking & MD
- **Docking:** `-9.813 kcal/mol` (`-9.834` / `-9.793`), `10` contacts, `1` polar (`ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, PHE575_A, PRO352_A, SER626_A`).
- **MD:** `STABLE_BINDER`, `1.37 A` RMSD, `-27.95 kcal/mol`.

## 5. Recommended Next Experiments
1. Human THP-1 / BMDM NLRP3 inflammasome IC50 (IL-1beta release & ATPase) with COX/5-LOX-independent readout.
2. Chemical/plasma stability check of the 1,3-dicarbonyl beta-keto carboxamide and diazole ring.
3. hERG, CYP450, and HepG2 cytotoxicity profiling.
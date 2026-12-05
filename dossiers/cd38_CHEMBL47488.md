# Scientific Audit Dossier: cd38_CHEMBL47488 (CHEMBL47488)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL47488` | PubChem `CID 12112720`  
**Chemical Class:** 10-Ketomorphinan / N-(naphthalen-2-ylmethyl)-3-hydroxy-10-ketomorphinan analogue  
**Canonical SMILES:** `O=C1c2ccc(O)cc2[C@@]23CCCC[C@H]2[C@@H]1N(Cc1ccc2ccccc2c1)CC3`  
**InChIKey:** `KYQHQUFUGAUIJV-SCTDOJESSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL47488` demonstrates favorable computational binding to human CD38 (consensus **-11.39 kcal/mol**, beating the `-10.48 kcal/mol` pearl cutoff; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **1.348 Å**, interaction energy **-22.94 kcal/mol**) and high novelty (`max_tanimoto = 0.1296`). However, it is an **under-profiled 10-ketomorphinan derivative** with only **5 ChEMBL/PubChem bioactivity records**, all from a single opioid receptor study (Zhang et al., *J. Med. Chem.* 2004, `PMID 14695830`). Directly measured affinities are sub-micromolar at **Kappa-opioid (`KOR Ki = 780 nM`)** and micromolar at **Mu-opioid (`MOR Ki = 2,200 nM`)**, with **zero** `<100 nM` verified off-targets, **zero** CD38 experimental data, and **zero** hERG/CYP/cytotoxicity/functional agonist-antagonist assays. Given its CNS-penetrant `TPSA = 40.54 Å²`, high lipophilicity (`alogp = 5.44`, 1 Ro5 violation), and a close morphinan cousin hitting MOR at `0.63 nM` (`CHEMBL48390`), **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation and opioid/hERG counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL47488`):
- **Formula / MW:** `C27H27NO2`, `397.52 Da`
- **Lipophilicity / Polarity:** `alogp = 5.44` (>5, 1 Lipinski Ro5 violation), `TPSA = 40.54 Å²` (high passive BBB permeability risk)
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 2`, `Aromatic rings = 3`
- **Drug-likeness:** `1` Ro5 violation (`alogp > 5`), `QED = 0.6255` (ChEMBL `0.63`), `NP-likeness = 0.38`
- **Development Status:** Catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** 1 ChEMBL MLSMR alert (`alert_id = 1029`, `Ketone`, `[#6]-C(=O)-[#6]`, priority 3) for the benzylic C10 ketone; `0` PAINS alerts.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL47488` / `CID 12112720`)
All 5 ChEMBL records (matched in PubChem `AID 147903`, `149121`, `149778`, `235163`, `235164`) come from Zhang et al. (*J. Med. Chem.* 2004, 47:165, Document `CHEMBL1148293`, `PMID 14695830`, guinea pig brain membrane radioligand binding):
- **Kappa-type opioid receptor (`CHEMBL3952`):** `Ki = 780 nM` (`pChEMBL = 6.11`, `[3H]-U-69,593`, `AID 149121`)
- **Mu-type opioid receptor (`CHEMBL4354`):** `Ki = 2,200 nM` (`pChEMBL = 5.66`, `[3H]DAMGO`, `AID 147903`)
- **Delta-type opioid receptor (`CHEMBL236`):** `Ki > 10,000 nM` (`[3H]naltrindole`, `AID 149778`)
- **Selectivity ratios:** `DOR/KOR > 13`, `DOR/MOR > 4.5`
- **Verified off-targets < 100 nM:** None on `CHEMBL47488`.
- **CD38 (`CHEMBL4660`) experimental activity:** `0` records.

### 3.2 Close Structural Cousins (~70% Tanimoto in ChEMBL)
The nearest ChEMBL neighbor (`CHEMBL48390`, `70.0%` similarity, from `CHEMBL1148293` / `PMID 14695830`) is a **potently active pan-opioid ligand**:
- `CHEMBL48390`: **Mu-opioid `Ki = 0.63 nM`** (`pChEMBL = 9.20`), **Kappa-opioid `Ki = 7.7 nM`** (`pChEMBL = 8.11`), **Delta-opioid `Ki = 9.7 nM`** (`pChEMBL = 8.01`).

### 3.3 Translational & Safety Considerations
- **CNS opioid liability:** Although the bulky N-(naphthalen-2-ylmethyl) group attenuates opioid binding ~100–3500-fold relative to `CHEMBL48390`, `KOR Ki = 780 nM` paired with `TPSA = 40.54 Å²` and `alogp = 5.44` creates credible risk of central kappa/mu opioid activity (dysphoria, sedation, or respiratory/dependency effects depending on agonist vs. antagonist efficacy, which was never measured).
- **ADMET & cardiac gaps:** Basic tertiary amine + high `alogp = 5.44` + polyaromatic naphthalene ring is a classic **hERG channel inhibition** and **CYP inhibition / low aqueous solubility** risk motif, yet zero hERG, CYP, or cytotoxicity data exist.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-11.39 kcal/mol`** (`conf1_kcal = -11.756 kcal/mol` on `4XJT`, `conf2_kcal = -11.024 kcal/mol` on `4XJS`; `Δ = 0.732 kcal/mol`), exceeding the CD38 pearl cutoff (`-10.48 kcal/mol`; target `AUROC = 0.7128`, `EF10 = 2.46`).
- **Contacted Residues (`8` heavy-atom contacts, `3` polar):** `ASP155_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, TRP125_A, TRP189_A, VAL185_A`. Engages core aromatic sensors **Trp125** and **Trp189**, plus **Glu146/Asp155** and `NA7402_A`, though **Thr221** and catalytic **Glu226** are absent.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.348 Å`**, interaction energy = **`-22.94 kcal/mol`** (moderate compared to top CD38 binders).

---

## 5. Recommended Next Experiments
1. **CD38 enzymatic assay:** Measure human recombinant CD38 NAD⁺ hydrolase/cyclase `IC50` (with kinetic solubility check given `alogp = 5.44`).
2. **Opioid functional panel:** Test human `KOR`, `MOR`, and `DOR` functional agonist/antagonist activity (cAMP/GTPγS) at `0.1–10 µM` to rule out CNS opioid pharmacology.
3. **hERG & metabolic stability:** Run automated `hERG` patch-clamp (`IC50`), CYP3A4/2D6 inhibition, and human liver microsome stability (dealkylation of N-naphthylmethyl could liberate active morphinan metabolites).
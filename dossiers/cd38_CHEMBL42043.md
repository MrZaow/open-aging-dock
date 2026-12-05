# Scientific Audit Dossier: cd38_CHEMBL42043 (CHEMBL42043)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL42043` | PubChem `CID 136079584`  
**Canonical SMILES:** `CC[C@@]1(O)C(=O)OCc2c1cc1n(c2=O)C(CC(C)=O)c2cc3c(O)cccc3nc2-1`  
**InChIKey:** `FTYQIABDFYBLLO-VXLWULRPSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL42043` is a camptothecin-class α-hydroxy-δ-lactone derivative that scored **-10.561 kcal/mol** in CD38 docking (`STABLE_BINDER` MD `1.763 Å`). However, ChEMBL and PubChem records (`7/7` active NCI tumor assays, `PMID 10397491`) verify that it is a **broad-spectrum cytotoxic anticancer agent (`GI50 = 1,000–7,500 nM` across 7 human tumor cell lines)**, belonging to a camptothecin/topoisomerase-I-class series whose close analog `CHEMBL332863` (`75%` sim) hits **`IC50 = 200 nM`** across a 56-tumor cell panel (`PMID 10714502`). Cytotoxic antineoplastic agents are strictly excluded from chronic preventive anti-aging therapy (`REJECTED_CLINICAL_SAFETY`).

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL42043`):
- **Formula / MW:** `C23H20N2O6`, `420.42 Da`
- **Lipophilicity / Polarity:** `alogp = 2.31`, `TPSA = 118.72 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 8`, `Rotatable bonds = 3`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6242` (ChEMBL `0.62`), `NP-likeness = 0.91`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`3` MLSMR alerts):** `MLSMR:Ketone` (`id = 1029`), `MLSMR:Ester` (`id = 1030`, reactive α-hydroxy-lactone E-ring), `MLSMR:Dye 2` (`id = 1057`).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL42043` / `CID 136079584`)
All 7 ChEMBL/PubChem bioassays (`7/7` active, `PMID 10397491`) demonstrate pan-cancer cytotoxicity:
- **ACHN (Renal, `CHEMBL614519`):** `GI50 = 1,000.0 nM` (`AID 10041`).
- **DU-145 (Prostate, `CHEMBL613508`):** `GI50 = 2,000.0 nM` (`AID 57904`).
- **OVCAR-8 (Ovarian, `CHEMBL612555`):** `GI50 = 3,500.0 nM` (`AID 147800`).
- **SF-268 (CNS, `CHEMBL613977`):** `GI50 = 4,000.0 nM` (`AID 200780`).
- **HOP-62 (Lung, `CHEMBL614643`):** `GI50 = 4,000.0 nM` (`AID 81349`).
- **NCI/ADR-RES (Breast, `CHEMBL613829`):** `GI50 = 5,000.0 nM` (`AID 103921`).
- **UACC-62 (Melanoma, `CHEMBL614610`):** `GI50 = 7,500.0 nM` (`AID 214578`).
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL43363` (84.5% sim, `PMID 10397491`): `ACHN GI50 = 440 nM`, `DU-145 GI50 = 600 nM`, `OVCAR-8/UACC-62 = 1,720 nM`.
- `CHEMBL332863` (75.0% sim, `PMID 10714502`): 56-tumor cell panel `IC50 = 200.0 nM`.
- `CHEMBL46904` (79.7% sim, `PMID 10397491`): `GI50 = 3,030–7,390 nM`.

### 3.3 Clinical & Geriatric Safety Rationale
Camptothecin-class cytotoxic agents induce DNA strand-break-driven apoptosis, causing dose-limiting myelosuppression (neutropenia, thrombocytopenia), severe GI toxicity/diarrhea, mucositis, and alopecia—wholly incompatible with chronic anti-aging administration.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.561 kcal/mol`** (`conf1_kcal = -10.918 kcal/mol` on `4XJT`, `conf2_kcal = -10.205 kcal/mol` on `4XJS`), beating `-10.48 kcal/mol` (`max_tanimoto = 0.1724`).
- **Contacted Residues (`8` contacts, `3` polar):** `ASP155_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD `1.763 Å`, interaction energy `-21.71 kcal/mol`.

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to verified pan-tumor cytotoxicity (`GI50 = 1–7.5 µM`, `PMID 10397491`) within a camptothecin-class oncology scaffold (`200 nM` cousin).
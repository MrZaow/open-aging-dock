# Scientific Audit Dossier: 15pgdh_CHEMBL59748 (`CHEMBL59748`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL59748` | PubChem `CID 44303712` | Catalog (`max_phase = null`)  
**SMILES:** `Cc1cc(NC(=O)C2C(=O)N3c4ccc(F)cc4Cc4cccc2c43)no1`  
**InChIKey:** `YIULFJPGIVINAZ-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL59748` is a tricyclic pyrrolo[3,2,1-ij]quinoline-1-carboxamide (`C20H14FN3O3`, `363.35 Da`) scoring `-10.352 kcal/mol` on 15-PGDH (`9PFL` `-9.838`, `9PFM` `-10.867`; `STABLE_BINDER` MD `1.544 Å`). However, live ChEMBL/PubChem evidence (`CHEMBL1125134`, PMID `2113951`, *J. Med. Chem.* 1990) shows it is an **orally active dual cyclooxygenase (`COX`) / 5-lipoxygenase (`5-LOX`) NSAID anti-inflammatory agent** that inhibits **prostaglandin G/H synthase (`COX`, `CHEMBL2095157`) at `IC50 = 7,200 nM` (`7.2 uM`)**, **`5-LOX` (`CHEMBL312`) at `IC50 = 2,800 nM` (`2.8 uM`)**, and **suppresses rat foot edema by `43.0%` at `33 mg/kg` PO**. Inhibiting COX directly **blocks PGE2 biosynthesis**, functionally **antagonizing the pro-regenerative PGE2-elevating mechanism of 15-PGDH inhibition** (Palla et al., *Science* 2021), while introducing chronic NSAID GI/renal/CV risks and two structural alerts (`Dundee beta-keto/anhydride 72`, `MLSMR Dye 11 1052`).

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL59748`):
- **Formula / MW:** `C20H14FN3O3`, `363.35 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.43`, `PSA = 75.44 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 2`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.7081` (ChEMBL `0.71`), `NP-likeness = -1.57`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`2` ChEMBL alerts):**
  1. `Dundee` **`beta-keto/anhydride`** (`alert_id: 72`, priority `4`, SMARTS `[C,c](=O)[CX4,CR0X3,O][C,c](=O)`) — reactive beta-dicarbonyl/1,3-dicarbonyl carboxamide motif.
  2. `MLSMR` **`Dye 11`** (`alert_id: 1052`, priority `3`, SMARTS `*=,:[#6]C([#6]=,:*)[#6]=,:*`).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL59748` / `CID 44303712`)
Three ChEMBL records exist from Document `CHEMBL1125134` (*J. Med. Chem.* 1990, PMID `2113951`):
- **Rat Cyclooxygenase / Prostaglandin G/H Synthase (`CHEMBL2095157`, RBL-1 cells):** **`IC50 = 7,200 nM`** (`7.2 uM`, `pChEMBL = 5.14`, assay `CHEMBL760771` / PubChem `AID 160880`).
- **Rat 5-Lipoxygenase (`CHEMBL312`, RBL-1 cells):** **`IC50 = 2,800 nM`** (`2.8 uM`, `pChEMBL = 5.55`, assay `CHEMBL619928` / PubChem `AID 6824`).
- **Rat Foot Edema (`CHEMBL376`, `Rattus norvegicus`):** **`43.0%` inhibition at `33 mg/kg` PO** (assay `CHEMBL800091`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL444828` (`81.4%` sim, PMID `2113951`):** Dual COX (`IC50 = 6.4 uM`) / 5-LOX (`IC50 = 1.2 uM`) inhibitor, `45%` rat foot edema inhibition.
- **`CHEMBL64304` (`72.6%` sim, PMID `2113951`):** COX `7.5 uM`, 5-LOX `13.0 uM`, `14%` edema inhibition.
- **`CHEMBL304899` (`70.5%` sim, PMID `2113951`):** `37%` edema inhibition.

### 3.3 Target-Mechanism Antagonism & Geriatric Safety
15-PGDH inhibition is pursued specifically to prevent PGE2 degradation and elevate tissue PGE2 (`Palla et al., Science 2021`). A dual COX/5-LOX inhibitor (`COX IC50 = 7.2 uM`) that suppresses prostaglandin synthesis *in vivo* (`43%` oral anti-inflammatory edema reduction) directly counteracts the desired 15-PGDH therapeutic mechanism and carries geriatric NSAID GI bleeding, nephrotoxicity, and cardiovascular risks alongside its `beta-keto/anhydride` (`72`) and `Dye 11` (`1052`) alerts.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.352 kcal/mol`** (`9PFL`: `-9.838 kcal/mol`, `9PFM`: `-10.867 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`15` contacts, `2` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, MET143_A, NAD301_A, PHE185_A, SER138_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** `STABLE_BINDER`, mean RMSD `1.544 Å`, interaction energy `-30.96 kcal/mol`.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Dual COX (`IC50 = 7.2 uM`) / 5-LOX (`2.8 uM`) inhibitor with *in vivo* oral NSAID activity (`43%` edema inhibition at `33 mg/kg`, PMID `2113951`) that directly antagonizes PGE2 synthesis on the 15-PGDH target, plus `Dundee beta-keto/anhydride` (`72`) and `MLSMR Dye 11` (`1052`) alerts.

# Scientific Audit Dossier: 15pgdh_CHEMBL4299885 (`CHEMBL4299885`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL4299885` (salt-free parent of `CHEMBL4127153` / `CHEMBL4125688`) | PubChem `CID 145946247` | Catalog (`max_phase = null`)  
**SMILES:** `C[C@@H](N[C@H]1CCN(c2cccc(C(F)(F)F)c2)C1)c1cccc2ccccc12`  
**InChIKey:** `CANQNTHVLCZCLU-APWZRJJASA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL4299885` is a chiral (R)-naphthylethylamino-1-(3-trifluoromethylphenyl)pyrrolidine (`C23H23F3N2`, `384.45 Da`). Although it exhibits strong computational binding to 15-PGDH (consensus Vina **`-10.471 kcal/mol`**, `9PFL` `-10.840`, `9PFM` `-10.103`; 37 °C OpenMM MD **`STABLE_BINDER`**, RMSD **`1.046 Å`**, interaction energy **`-42.50 kcal/mol`**) and zero ChEMBL structural alerts, ChEMBL 100%-similarity salt-form matching reveals that `CHEMBL4299885` is the free-base/salt-free form of **`CHEMBL4127153`** and **`CHEMBL4125688`** (`CHEMBL4118154`, PMID `29724589`). These identical-connectivity salt entries are **potently active (`IC50 = 9.7–13.1 nM`) calcimimetic agonists/PAMs of the human extracellular calcium-sensing receptor (`CaSR`, `CHEMBL2516`)**, exhibit **potent CYP2D6 inhibition (`85.1%–87.5%`)**, **extreme hepatic microsomal clearance (`CL = 171–421 mL/min/g`)**, and extreme lipophilicity (`ALogP = 5.79`, `PSA = 15.27 Å²`). Sub-15 nM CaSR modulation and severe CYP2D6/PK liabilities preclude chronic anti-aging repurposing.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL4299885`):
- **Formula / MW:** `C23H23F3N2`, `384.45 Da`
- **Lipophilicity / Polarity:** **`ALogP = 5.79`**, **`PSA = 15.27 Å²`** (highly lipophilic, extreme CNS BBB penetration)
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 2`, `Rotatable bonds = 4`, `Aromatic rings = 3`
- **Drug-likeness:** `1` Lipinski Ro5 violation (`ALogP > 5`), `QED = 0.6126` (ChEMBL `0.61`), `NP-likeness = -1.44`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct & Salt-Parent Bioactivity Data (`CHEMBL4127153` / `CHEMBL4125688`, `100%` 2D Sim)
While `CHEMBL4299885` itself lists `0` direct activity rows (having been standardized as the salt-free parent), its `100%`-similarity salt forms in Document `CHEMBL4118154` (*Bioorg. Med. Chem.* 2018, PMID `29724589`) carry full experimental pharmacology:
- **`CHEMBL4127153` (`100%` sim):**
  - **Human CaSR (`CHEMBL2516`):** **`IC50 = 13.1 nM`** (calcimimetic potency); `CHEMBL1878` `EC50 = 450.0 nM` (`0.45 uM`).
  - **Cytochrome P450 2D6 (`CHEMBL289`):** **`85.1%` and `87.5%` inhibition** (major DDI risk for polypharmacy elderly patients).
  - **Hepatic Microsomal Clearance (`CHEMBL612558` ADMET):** **`CL = 171.0 mL/min/g`** and **`370.0 mL/min/g`** (rapid metabolic turnover).
- **`CHEMBL4125688` (`100%` sim):**
  - **Human CaSR (`CHEMBL2516`):** **`IC50 = 9.7 nM`**; `CHEMBL1878` `EC50 = 430.0 nM` (`0.43 uM`).
  - **CYP2D6 (`CHEMBL289`):** `60.0%` inhibition; **Hepatic CL:** `302.0–421.0 mL/min/g`.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL4125917` (`88.7%` sim, PMID `29724589`):** CaSR **`IC50 = 2.1 nM`**, CYP2D6 **`87.6%`** inhibition, hepatic CL `610–662 mL/min/g`.
- **`CHEMBL4126057` (`75.4%` sim, PMID `29724589`):** CaSR **`IC50 = 4.3 nM`**, CYP2D6 `61.2%` inhibition, hepatic CL `206–270 mL/min/g`.

### 3.3 Clinical & Geriatric Safety Assessment
Systemic `9.7–13.1 nM` CaSR activation causes hypocalcemia, parathyroid hormone (PTH) suppression, tetany, and QTc-prolongation/arrhythmia risk in older adults. Combined with `85–87.5%` CYP2D6 inhibition, extreme lipophilicity (`ALogP = 5.79`, `PSA = 15.27 Å²`), and `171–421 mL/min/g` microsomal clearance, clinical repurposing is unsafe.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.471 kcal/mol`** (`9PFL`: `-10.840 kcal/mol`, `9PFM`: `-10.103 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`17` contacts, `1` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** `STABLE_BINDER`, mean RMSD `1.046 Å`, interaction energy `-42.50 kcal/mol`.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Salt-free form of `CHEMBL4127153` / `CHEMBL4125688` (`CID 145946247`), a `9.7–13.1 nM` CaSR calcimimetic (PMID `29724589`) with `85.1%–87.5%` CYP2D6 inhibition, `171–421 mL/min/g` hepatic clearance, and `ALogP = 5.79`.

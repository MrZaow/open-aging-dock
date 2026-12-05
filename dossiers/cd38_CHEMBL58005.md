# Scientific Audit Dossier: cd38_CHEMBL58005 (CHEMBL58005)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL58005` | PubChem `CID 13656060`  
**Canonical SMILES:** `O=C1CC2Cc3cc(-n4cnc5c4CCCC5)ccc3C2=NN1`  
**InChIKey:** `YCTWZXGGKWVBIR-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL58005` (a tetrahydrobenzimidazolyl-indenopyridazinone) scored **-10.534 kcal/mol** in CD38 docking with `QED = 0.8773`, `0` alerts, and `STABLE_BINDER` OpenMM MD (`1.373 Å` RMSD). However, direct experimental pharmacology (`PMID 2822927`) proves it is an **ultra-potent *in vivo* positive cardiac inotrope (`ED50 = 0.05 mg/kg` i.v. in anesthetized dogs for `+50%` myocardial `dP/dt max`) and cAMP PDE3 inhibitor (`IC50 = 1,200.0 nM`, `AID 157144`)**. Chronic PDE3 inhibition / positive cardiac inotropy carries severe arrhythmogenic and cardiovascular mortality risk in older adults, mandating **`REJECTED_CLINICAL_SAFETY`**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL58005`):
- **Formula / MW:** `C18H18N4O`, `306.37 Da`
- **Lipophilicity / Polarity:** `alogp = 2.15`, `TPSA = 59.28 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 1`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.8773` (ChEMBL `0.88`), `NP-likeness = -0.70`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL58005` / `CID 13656060`)
Both ChEMBL records (`2/3` PubChem entries active, `PMID 2822927`) prove cardiotonic PDE3 pharmacology:
- **In vivo canine myocardial contractility (`Canis familiaris`, `CHEMBL373`):** **`ED50 = 0.05 mg/kg`** i.v. to achieve a 50% increase in `dP/dt max` in anesthetized dogs.
- **cAMP Phosphodiesterase 3 (`CHEMBL2094125`):** **`IC50 = 1,200.0 nM`** (`pChEMBL = 5.92`, PubChem `AID 157144`).
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
`0` ChEMBL molecules met `>= 70%` Tanimoto threshold; structurally, `CHEMBL58005` is an indenopyridazinone analog of classic pimobendan/imazodan cardiotonic PDE3 inhibitors.

### 3.3 Clinical & Geriatric Safety Rationale
An `ED50 = 0.05 mg/kg` i.v. cardiac contractility dose corresponds to sub-milligram systemic cardiotonic potency in mammals. Chronic oral PDE3 inhibition increases intracellular cardiac cAMP, myocardial oxygen demand, ventricular/atrial arrhythmias, and sudden cardiac death in elderly and cardiovascular-risk populations.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.534 kcal/mol`** (`conf1_kcal = -11.081 kcal/mol` on `4XJT`, `conf2_kcal = -9.986 kcal/mol` on `4XJS`), beating `-10.48 kcal/mol` (`max_tanimoto = 0.1566`).
- **Contacted Residues (`9` contacts, `3` polar):** `ASP155_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD `1.373 Å`, interaction energy `-26.12 kcal/mol`.

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to potent *in vivo* positive cardiac inotropy (`ED50 = 0.05 mg/kg` i.v.) and PDE3 inhibition (`1,200 nM`, `PMID 2822927`).
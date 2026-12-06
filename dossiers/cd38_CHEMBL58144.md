# Scientific Audit Dossier: cd38_CHEMBL58144 (`CHEMBL58144`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL58144` (`Catalog`, `ChEMBL37`)  
**SMILES:** `CN1C2CCC1CC(NC(=O)n1cc(-c3ccccc3)c3ccccc31)C2` | **InChIKey:** `VWPSUDFXFCKZHR-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL58144` is an `N`-tropane 3-phenyl-1H-indole-1-carboxamide that passes CD38 Vina docking (**`-10.76 kcal/mol`** consensus; `4XJT`: **`-11.156 kcal/mol`**, `4XJS`: **`-10.364 kcal/mol`**, `7` contacts / `1` polar, lacking catalytic `GLU146_A` and `TRP125_A`) and OpenMM MD (**`STABLE_BINDER`**, `mean RMSD = 2.729 Å`, `mean interaction = -39.62 kcal/mol`). However, `CHEMBL58144` is an **ultra-potent, BBB-penetrant (`PSA = 37.27 Å²`, `ALogP = 4.49`) in vivo serotonin `5-HT3` receptor antagonist**, blocking the 5-HT-evoked cardiac Bezold-Jarisch reflex in rats at **`ID50 = 0.0051 mg/kg` (`5.1 ug/kg` IV, `PMID 2362271`)**, within a series of `1.6–2.0 ug/kg` `5-HT3` antagonists (`CHEMBL58823`, `CHEMBL292205`). Because systemic `5-HT3` receptor saturation occurs at microgram/kg doses (equivalent to low-nanomolar target engagement well below the `100 nM` off-target threshold) with CNS/cardiac-autonomic/GI risks in elderly patients and `0` CD38 evidence, **`REJECTED_CLINICAL_SAFETY`** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL58144`):
- **Formula / MW:** `C23H25N3O` / `359.47 Da` (`27` heavy atoms; `max_tanimoto = 0.2073` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.7318` (`0.73` ChEMBL weighted), `ALogP = 4.49`, **`PSA = 37.27 Å²`** (highly lipophilic, BBB-permeant basic tropane amine), `HBD = 1`, `HBA = 3`, `RTB = 2`, `3` aromatic rings, `0` Ro5 violations.
- **Structural Alerts (`0`):** `0` ChEMBL structural alerts, `0` mechanisms, `0` drug warnings.

---

## 3. ChEMBL, Cousin Series & Literature Evidence
- **Direct Bioactivity (`CHEMBL58144`, `1` record, Document `CHEMBL1124838`, `PMID 2362271`, *J Med Chem* 1990):**
  - **Serotonin 3 (`5-HT3`) receptor (`CHEMBL2094116`)** potent in vivo antagonist potency in rats (antagonism of 5-HT-evoked reflex bradycardia / Bezold-Jarisch reflex, `CHEMBL617712`): **`ID50 = 0.0051 mg/kg` (`5.1 ug/kg`)**.
- **Close Cousins (`sim70_count = 3`, `2` non-self, `PMID 2362271`):**
  - `CHEMBL58823` (`73.5%` sim): rat `5-HT3` Bezold-Jarisch **`ID50 = 0.0016 mg/kg` (`1.6 ug/kg`)**.
  - `CHEMBL292205` (`70.6%` sim): rat `5-HT3` Bezold-Jarisch **`ID50 = 0.002 mg/kg` (`2.0 ug/kg`)**.
- **Gaps:** `0` CD38 (`CHEMBL4660`) records; `0` hERG data (`ALogP = 4.49` + basic tropane tertiary amine + indole is a classic hERG/QT risk motif); `PubChem PUG REST` returned `HTTP 503` during the audit window.

---

## 4. CD38 Pocket Engagement & Clinical Safety Verdict
- **Docking & MD:** Vina consensus **`-10.76 kcal/mol`** (`4XJT`: `-11.156`; `4XJS`: `-10.364`), contacting `LYS190_A`, `NA7402_A`, `SER186_A`, `THR221_A`, `TRP189_A`, `VAL185_A`, `VAL225_A` (**`1` polar contact only; misses catalytic `GLU146_A` and `TRP125_A`**). MD: `STABLE_BINDER` (`RMSD = 2.729 Å`, `-39.62 kcal/mol`).
- **Geriatric/Preventative Safety Assessment:** **REJECTED_CLINICAL_SAFETY.** Ultra-potent `5.1 ug/kg` in vivo `5-HT3` antagonism with high lipophilicity (`ALogP = 4.49`) and low `PSA = 37.27 Å²` (CNS entry + basic tropane amine cardiac/autonomic/GI `5-HT3` blockade liabilities) makes chronic preventive anti-aging use unsafe.
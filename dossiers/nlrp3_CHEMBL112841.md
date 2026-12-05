# Scientific Audit Dossier: nlrp3_CHEMBL112841 (CHEMBL112841)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL112841` | PubChem `CID 15548724`  
**Canonical SMILES:** `OC(COc1cc(F)cc2c1OCCC2)CN1CCC2(CC1)OCc1c2ccc2ccccc12`  
**InChIKey:** `VHHQYCSMTQAWIB-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL112841` is a chromane-spiro[isobenzofuran-piperidine] amino-alcohol with a consensus Vina score of **-9.619 kcal/mol** against the NLRP3 NACHT pocket. Experimental pharmacology confirms it is an ultra-potent **dual CNS serotonergic ligand**: **5-HT1A receptor `Ki = 5.5 nM`** (`pChEMBL = 8.26`) and **serotonin transporter (SERT) `Ki = 72.0 nM`** (`pChEMBL = 7.14`, PMID `10576696`). Because chronic systemic administration of a `5.5 nM` 5-HT1A agonist/ligand + `72 nM` SSRI poses severe CNS, autonomic, orthostatic/fall, and serotonergic drug-interaction risks in older adults, the compound is classified as **`REJECTED_CLINICAL_SAFETY`**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL112841`):
- **Formula / MW:** `C28H30FNO4`, `463.55 Da`
- **Lipophilicity / Polarity:** `alogp = 4.57` (elevated lipophilicity), `TPSA = 51.16 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 5`, `Rotatable bonds = 5`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6011` (ChEMBL `0.60`), `NP-likeness = -0.38`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL112841` / `CID 15548724`)
All 3 ChEMBL / PubChem records (`3/3` active) stem from PMID `10576696`:
- **5-hydroxytryptamine receptor 1A (`CHEMBL214`, human cloned in HeLa):** `Ki = 5.5 nM` (`pChEMBL = 8.26`, PubChem `AID 3840`, `[3H]-5-HT` displacement).
- **5-hydroxytryptamine receptor 1A (`CHEMBL214`, functional `[35S]-GTPγS`):** Active (`AID 3518`, numerical EC50 unspecified in ChEMBL record).
- **Sodium-dependent serotonin transporter (`CHEMBL313`, rat cortex):** `Ki = 72.0 nM` (`pChEMBL = 7.14`, PubChem `AID 187171`, `[3H]-citalopram` displacement).
- **NLRP3 (`CHEMBL1741208`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL111021` (76.0% sim): Same dual 5-HT1A / SERT scaffold from PMID `10576696` with **5-HT1A `Ki = 2.8 nM`** (`EC50 > 10,000 nM`) and **SERT `Ki = 49.0 nM`**.

### 3.3 Clinical & Geriatric Safety Rationale
A `5.5 nM` 5-HT1A receptor modulator combined with `72 nM` SERT blockade in a lipophilic (`alogp = 4.57`, `TPSA = 51.16 Å²`) basic amine is a high-potency CNS antidepressant-class pharmacophore. In elderly cohorts, chronic exposure carries high risk of hyponatremia/SIADH, falls, autonomic/cardiovascular perturbation, and serotonin toxicity with common geriatric co-medications. High lipophilicity + basic spiro-piperidine amine also raises hERG/phospholipidosis concern.

---

## 4. NLRP3 Pocket Engagement & Docking Assessment
- **Docking (AutoDock Vina):** Consensus **`-9.619 kcal/mol`** (`conf1_kcal = -9.685 kcal/mol` on `7ALV`, `conf2_kcal = -9.553 kcal/mol` on `7PZC`), exceeding the `-9.24 kcal/mol` pearl cutoff (`max_tanimoto = 0.1717`).
- **Contacted Residues (`9` contacts, `3` polar):** `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, LEU628_A, PHE575_A, PRO352_A, TYR632_A`.
- **MD Status:** Not run (`null`).

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to primary sub-10 nM 5-HT1A (`Ki = 5.5 nM`) and sub-100 nM SERT (`Ki = 72.0 nM`) serotonergic CNS pharmacology (`PMID 10576696`).
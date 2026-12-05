# Scientific Audit Dossier: nlrp3_CHEMBL111476 (CHEMBL111476)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL111476` | PubChem `CID 44338255`  
**Canonical SMILES:** `C[C@]12C=CC(=O)NC1CCC1C2CC[C@]2(C)C(C(=O)Nc3ccccc3F)CCC12`  
**InChIKey:** `NMPUFHPNLBRJGC-JAKPRZHHSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL111476` is a 4-azasteroid-17-carboxamide (finasteride-class steroidal backbone) that docked into the NLRP3 NACHT pocket at **-9.435 kcal/mol** (`max_tanimoto = 0.1687`, `QED = 0.7439`). However, ChEMBL and PubChem bioassays verify that it is an **ultra-potent, sub-nanomolar dual inhibitor of human steroid 5-alpha-reductase** (`type 2 IC50 < 0.1 nM`, `type 1 IC50 = 7.9 nM`, PMID `7650670`). Chronic systemic androgen-pathway ablation/endocrine disruption is explicitly disqualifying for preventive anti-aging therapy under geriatric safety criteria (`REJECTED_CLINICAL_SAFETY`).

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL111476`):
- **Formula / MW:** `C25H31FN2O2`, `410.53 Da`
- **Lipophilicity / Polarity:** `alogp = 4.68`, `TPSA = 58.20 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 2`, `Rotatable bonds = 2`, `Aromatic rings = 1`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.7439` (ChEMBL `0.74`), `NP-likeness = 1.00` (steroidal core)
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL111476` / `CID 44338255`)
Both ChEMBL/PubChem records (`2/2` active) establish potent dual 5-alpha-reductase inhibition (`PMID 7650670`):
- **3-oxo-5-alpha-steroid 4-dehydrogenase 2 (`CHEMBL1856`, human recombinant type 2):** `IC50 < 0.1 nM` (PubChem `AID 207443`, reported `0.0001 µM`).
- **3-oxo-5-alpha-steroid 4-dehydrogenase 1 (`CHEMBL1787`, human recombinant type 1):** `IC50 = 7.9 nM` (`pChEMBL = 8.10`, PubChem `AID 207459`).
- **NLRP3 (`CHEMBL1741208`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
All 7 nearest analogs (`78.5%–83.9%` similarity, `PMID 7650670` and `PMID 9135028`) belong to the same 4-azasteroid dual 5-alpha-reductase inhibitor series:
- `CHEMBL108612` (83.9%): Type 2 `< 1.0 nM`, Type 1 `130.0 nM`.
- `CHEMBL107565` (82.3%): Type 2 `< 0.1 nM`, Type 1 `30.3 nM`.
- `CHEMBL109232` (82.3%): Type 2 `< 1.0 nM`, Type 1 `12.9 nM`.
- `CHEMBL110288` (80.0%): Type 2 `< 0.1 nM`, Type 1 `5.6 nM` (`Ki = 1.3 nM` / `12.0 nM`).
- `CHEMBL278787` (80.0%): Type 2 `< 0.1 nM`, Type 1 `5.6 nM` (`PMID 9135028`).

### 3.3 Clinical & Geriatric Safety Rationale
Sub-nanomolar dual 5-alpha-reductase 1/2 inhibition suppresses systemic and neurosteroid/DHT signaling, causing sexual dysfunction, gynecomastia, depression/neurosteroid depletion, sarcopenia/metabolic perturbations, and teratogenic risk. This hormonal mechanism precludes chronic geroprotective repurposing.

---

## 4. NLRP3 Pocket Engagement & Docking Assessment
- **Docking (AutoDock Vina):** Consensus **`-9.435 kcal/mol`** (`conf1_kcal = -9.563 kcal/mol` on `7ALV`, `conf2_kcal = -9.307 kcal/mol` on `7PZC`), exceeding the `-9.24 kcal/mol` cutoff.
- **Contacted Residues (`11` contacts, `2` polar):** `ALA227_A, ALA228_A, ARG578_A, GLN624_A, ILE411_A, ILE574_A, PHE575_A, PRO352_A, SER626_A, THR439_A`.
- **MD Status:** Not run (`null`).

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to picomolar/single-digit nanomolar dual 5-alpha-reductase inhibition (`IC50 < 0.1 nM` type 2, `7.9 nM` type 1, `PMID 7650670`).
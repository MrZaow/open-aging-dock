# Scientific Audit Dossier: cd38_CHEMBL40936 (CHEMBL40936)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL40936` | PubChem `CID 478759`  
**Canonical SMILES:** `Cc1cc(-c2ccc3c(=O)c(C(N)=O)cn(-c4ccc(F)cc4)c3c2)on1`  
**InChIKey:** `VQOBFKSJHNGXJQ-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL40936` (1-(4-fluorophenyl)-7-(5-methylisoxazol-3-yl)-4-oxo-1,4-dihydroquinoline-3-carboxamide) achieves an ensemble Vina docking score of **-10.563 kcal/mol** in the human CD38 NAD⁺ pocket (`4XJT = -11.014 kcal/mol`), engaging **9** contacts and **3** polar interactions with zero ChEMBL structural alerts and favorable drug-like metrics (`MW = 363.35`, `alogp = 3.19`, `TPSA = 91.12 Å²`). Compared with phenyl analog `CHEMBL41645`, replacing the C7 phenyl with a 5-methylisoxazole improves cellular tolerance (`Vero MTL > 100.0 µg/mL` vs `12.5 µg/mL`) while preserving acute oral tolerance in mice (`MTD > 200.0 mg/kg`, `PMID 8388470`). However, **37 °C OpenMM MD has not been run** and **CD38 enzymatic, hERG, CYP, and mammalian kinase/target data are absent**, requiring **`UNCERTAIN_NEEDS_DATA`**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL40936`):
- **Formula / MW:** `C20H14FN3O3`, `363.35 Da`
- **Lipophilicity / Polarity:** `alogp = 3.19`, `TPSA = 91.12 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 5`, `Rotatable bonds = 3`, `Aromatic rings = 4`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6051` (ChEMBL `0.61`), `NP-likeness = -1.42`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL40936` / `CID 478759`)
All 4 ChEMBL records originate from PMID `8388470` (`6` PubChem assays total, `0` flagged active):
- **HSV-2 (`CHEMBL370`) plaque reduction in Vero cells:** `MIC = 0.26 µg/mL` (~0.72 µM); Vero cell maximum tolerated level **`MTL > 100.0 µg/mL`** (>275 µM, favorable cellular selectivity window).
- **Oral female mouse HSV-2 model (`CHEMBL370`):** Acute **`MTD > 200.0 mg/kg`** (`MED` not numerically populated).
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
No neighbors met `>= 70%` Tanimoto; nearest threshold hit `CHEMBL42058` (`70.0%` rounded from `69.9999988%`, `PMID 8388470`) showed HSV-2 `MIC = 0.25 µg/mL`, Vero `MTL > 100.0 µg/mL`, and mouse oral `MTD > 100.0 mg/kg`.

### 3.3 Safety & Developability Gaps
Although acute mouse oral tolerance (`> 200 mg/kg`) and Vero viability (`> 100 µg/mL`) are encouraging, the host-cell or viral target responsible for HSV-2 inhibition is undocumented, and **hERG**, **CYP inhibition**, **4-aromatic-ring solubility**, and **chronic repeat-dose safety** remain untested.

---

## 4. CD38 Pocket Engagement & Docking Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.563 kcal/mol`** (`conf1_kcal = -11.014 kcal/mol` on `4XJT`, `conf2_kcal = -10.113 kcal/mol` on `4XJS`), beating the `-10.48 kcal/mol` cutoff (`max_tanimoto = 0.2532`).
- **Contacted Residues (`9` contacts, `3` polar):** `ASP156_A, GLU146_A, LEU145_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A`.
- **MD Status:** Not run (`null`).

---

## 5. Recommended Next Experiments
1. **37 °C OpenMM MD validation:** Confirm pose retention (`RMSD < 2.5 Å`) in `4XJT`.
2. **CD38 enzymatic `IC50`:** Recombinant human CD38 NAD⁺ hydrolase/cyclase inhibition (`0.05–30 µM` + detergent control).
3. **Safety & ADMET:** `hERG` patch-clamp, CYP450 panel, kinetic PBS solubility, and 72 h HepG2 cytotoxicity.
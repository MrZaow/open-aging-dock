# Scientific Audit Dossier: cd38_CHEMBL97303 (CHEMBL97303)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL97303` | PubChem `CID 44327346` (`136110886`)  
**Canonical SMILES:** `Fc1ccc(CC/N=C2\N=C(NCCc3ccc(F)cc3)c3ccccc32)cc1`  
**InChIKey:** `YGHKMLLTCNZHJQ-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL97303` (a bis-(4-fluorophenethyl)amino-iminoquinazoline) achieves an ensemble Vina docking score of **-10.6 kcal/mol** against human CD38 (`4XJT = -11.391 kcal/mol`) and **exceptional 37 °C OpenMM MD stability (`STABLE_BINDER`, `1.081 Å` mean RMSD, `-33.56 kcal/mol` interaction energy)** with `0` ChEMBL structural alerts and `0` Ro5 violations. Its only known pharmacology is **micromolar C3a anaphylatoxin receptor (`CHEMBL4761`) antagonism (`IC50 = 3.1–11.4 µM`, PMID `11597407`)**, with no sub-micromolar off-targets detected. However, elevated lipophilicity (`alogp = 4.55`), low polarity (`TPSA = 36.75 Å²`), and **complete absence of CD38 biochemical, hERG, CYP, and chronic safety data** require **`UNCERTAIN_NEEDS_DATA`**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL97303`):
- **Formula / MW:** `C24H21F2N3`, `389.45 Da`
- **Lipophilicity / Polarity:** `alogp = 4.55`, `TPSA = 36.75 Å²` (BBB permeability / lipophilic distribution risk)
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 2`, `Rotatable bonds = 6`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.66` (`0.66`), `NP-likeness = -0.68`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL97303` / `CID 44327346`)
All 6 ChEMBL records (`2/6` active in PubChem) stem from PMID `11597407`:
- **Human neutrophil C3aR Ca²⁺ mobilization (`CHEMBL372`):** `IC50 = 3,100.0 nM` (`pChEMBL = 5.51`, `AID 91166`).
- **Human eosinophil C3a-induced chemotaxis (`CHEMBL372`):** `IC50 = 6,500.0 nM` (`pChEMBL = 5.19`, `AID 91102`).
- **Human neutrophil C3a receptor binding (`CHEMBL4761`):** `IC50 = 11,410.0 nM` (`pChEMBL = 4.94`).
- **Rat C3a-induced wheal formation (`CHEMBL4761`):** `44%` inhibition at `15 mg/kg` PO, `72%` at `30 mg/kg` PO, `73%` at `30 mg/kg` IP.
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL319113` (77.3% sim, `PMID 11597407`): C3aR binding `IC50 = 13,400 nM`.
- `CHEMBL313866` (76.7% sim, `PMID 11597407`): C3aR binding `IC50 = 7,160 nM`, Ca²⁺ `8,200 nM`, chemotaxis `10,200 nM`.
- `CHEMBL93713` (76.7% sim, `PMID 11597407`): C3aR binding `IC50 = 6,140 nM`, Ca²⁺ `3,300 nM`, chemotaxis `6,500 nM`.

### 3.3 Safety & Developability Gaps
No sub-1 µM off-targets are recorded, and micromolar C3aR antagonism may even complement anti-inflammaging if separated from immune suppression. However, the basic lipophilic di-phenethyl-quinazoline (`alogp = 4.55`, `TPSA = 36.75 Å²`) requires **hERG**, **CYP**, **BBB/CNS**, and **complement immune-competence** profiling before advancement.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.6 kcal/mol`** (`conf1_kcal = -11.391 kcal/mol` on `4XJT`, `conf2_kcal = -9.809 kcal/mol` on `4XJS`), beating the `-10.48 kcal/mol` cutoff (`max_tanimoto = 0.1647`).
- **Contacted Residues (`7` contacts, `3` polar):** `GLU146_A, LYS190_A, NA7402_A, SER186_A, SER224_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A`.
- **Molecular Dynamics (37 °C OpenMM):** **`STABLE_BINDER`**, mean ligand RMSD = **`1.081 Å`**, mean protein-ligand interaction energy = **`-33.56 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **CD38 enzymatic `IC50`:** Recombinant human CD38 NAD⁺ hydrolase/cyclase inhibition (`0.1–30 µM` + detergent control).
2. **Safety panel:** `hERG` patch-clamp (`IC50`), CYP3A4/2D6 inhibition, and kinetic solubility.
3. **Human C3aR selectivity:** Confirm selectivity window over complement C3aR signaling.
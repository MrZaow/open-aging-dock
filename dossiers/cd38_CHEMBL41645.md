# Scientific Audit Dossier: cd38_CHEMBL41645 (CHEMBL41645)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL41645` | PubChem `CID 478723`  
**Canonical SMILES:** `NC(=O)c1cn(-c2ccc(F)cc2)c2cc(-c3ccccc3)ccc2c1=O`  
**InChIKey:** `FUONBRHXSQRZEN-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL41645` (a 1-(4-fluorophenyl)-4-oxo-7-phenyl-1,4-dihydroquinoline-3-carboxamide) exhibits strong computational binding in the human CD38 pocket (**-10.607 kcal/mol** ensemble Vina, `4XJT = -11.333 kcal/mol`), **exceptional OpenMM MD stability (`STABLE_BINDER`, `1.107 Å` mean RMSD, `-32.45 kcal/mol` interaction energy)**, zero ChEMBL structural alerts, and `0` Ro5 violations. Prior literature (`PMID 8388470`) reported *in vitro* anti-HSV-2 activity (`MIC = 0.82 µg/mL`) and oral mouse `MTD > 200 mg/kg`, yet mammalian Vero cell maximum tolerated concentration (`MTL = 12.5 µg/mL`, ~35 µM) and a closely related analog's lower mouse `MTD = 50 mg/kg` (`CHEMBL41434`) indicate potential host cytotoxicity/solubility limits, while **CD38, hERG, CYP, and human kinase data are completely absent**. Hence **`UNCERTAIN_NEEDS_DATA`** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL41645`):
- **Formula / MW:** `C22H15FN2O2`, `358.37 Da`
- **Lipophilicity / Polarity:** `alogp = 3.90`, `TPSA = 65.09 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 3`, `Aromatic rings = 4`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6037` (ChEMBL `0.60`), `NP-likeness = -0.92`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL41645` / `CID 478723`)
All 4 ChEMBL records originate from PMID `8388470` (6 PubChem assays total, `0` flagged active):
- **HSV-2 (`CHEMBL370`) plaque reduction in Vero cells:** `MIC = 0.82 µg/mL` (~2.3 µM); Vero cell `MTL = 12.5 µg/mL` (~34.9 µM).
- **Oral female mouse HSV-2 model (`CHEMBL370`):** `MTD > 200.0 mg/kg` (`MED` not numerically populated).
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL129102` (80.9% sim, `DOI:10.1016/0960-894X(95)00041-Q`): Calpain-1 catalytic subunit (`CHEMBL3891`) inactive (`Inhibition < 10.0%`).
- `CHEMBL41434` (79.6% sim, `PMID 7629793`, `PMID 8388470`): HSV-2 `MIC = 0.24 µg/mL`, Vero `MTL = 6.25 µg/mL`, mouse oral `MED = 25.0 mg/kg`, **`MTD = 50.0 mg/kg`**.
- `CHEMBL288661` (76.5% sim, `PMID 8388470`): Mouse `MED = 25.0 mg/kg`, `MTD = 100.0 mg/kg`.
- `CHEMBL288294` (72.0% sim, `PMID 8388470`): HSV-2 `MIC = 0.78 µg/mL`, Vero `MTL = 6.25 µg/mL`, mouse `MTD = 50.0 mg/kg`.

### 3.3 Clinical & Developability Considerations
While `CHEMBL41645` tolerated `> 200 mg/kg` acutely in mice, its 4-aromatic-ring planar quinolone-carboxamide scaffold (`4` aromatic rings) exhibits mammalian Vero cell intolerance at `12.5 µg/mL` and related series members show `50–100 mg/kg` mouse MTD. Mechanism of antiviral action (possible viral/host DNA or kinase interaction) and **hERG / CYP / HepG2 cytotoxicity** remain uncharacterized.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.607 kcal/mol`** (`conf1_kcal = -11.333 kcal/mol` on `4XJT`, `conf2_kcal = -9.88 kcal/mol` on `4XJS`; spread `Δ = 1.453 kcal/mol`), beating the `-10.48 kcal/mol` cutoff (`max_tanimoto = 0.2133`). Notably, `4XJT`/`4XJS` co-crystal ligands are 4-aminoquinoline-8-carboxamides, sharing geometric complementarity in the NAD⁺ cleft.
- **Contacted Residues (`7` contacts, `2` polar):** `GLU146_A, LEU145_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A`.
- **Molecular Dynamics (37 °C OpenMM):** **`STABLE_BINDER`**, very low mean ligand RMSD = **`1.107 Å`**, mean protein-ligand interaction energy = **`-32.45 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **CD38 enzymatic `IC50`:** Recombinant human CD38 NAD⁺ hydrolase and cyclase inhibition curve (`0.05–50 µM` with detergent control).
2. **Mammalian cytotoxicity & mechanistic safety:** 72 h HepG2/PBMC viability (`CC50`) and kinase/topoisomerase counter-screen to clarify the Vero `MTL = 12.5 µg/mL` signal.
3. **hERG, CYP, and kinetic solubility:** Essential given `4` aromatic rings (`alogp = 3.90`).
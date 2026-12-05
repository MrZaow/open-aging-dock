# Scientific Audit Dossier: cd38_CHEMBL38599 (CHEMBL38599)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL38599` | PubChem `CID 44287575`  
**Canonical SMILES:** `CC1(C)Oc2ccc(C#N)cc2C2=C1OC(c1ccccc1)c1cccn12`  
**InChIKey:** `HTOJULRHARTVDL-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL38599` (a chromene-fused dihydrofuro-indolizine carbonitrile) delivers a remarkably consistent ensemble Vina score against human CD38 (**-10.615 kcal/mol**, beating the `-10.48 kcal/mol` pearl cutoff with only `0.01 kcal/mol` inter-conformer spread), high scaffold novelty (`max_tanimoto = 0.125`), zero ChEMBL structural alerts, and **verified 37 °C OpenMM MD stability (`STABLE_BINDER`, `1.652 Å` mean RMSD)**. However, experimental coverage is limited to two older *in vitro* guinea pig smooth-muscle relaxation assays (`IC50 > 2,000 nM`, `DOI:10.1016/S0960-894X(00)80437-0`), with **zero** CD38, hERG, CYP, cytotoxicity, or PK data and elevated lipophilicity (`alogp = 4.87`). It is therefore classified as **`UNCERTAIN_NEEDS_DATA`**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL38599`):
- **Formula / MW:** `C23H18N2O2`, `354.41 Da`
- **Lipophilicity / Polarity:** `alogp = 4.87` (near Ro5 boundary; solubility/CYP risk), `TPSA = 47.18 Å²`
- **H-bond / Flexibility:** `HBD = 0`, `HBA = 4`, `Rotatable bonds = 1` (rigid polycycle), `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6264` (ChEMBL `0.63`), `NP-likeness = -0.30`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL38599` / `CID 44287575`)
- **Guinea pig trachealis smooth muscle (`Cavia porcellus`, `CHEMBL369`):** `IC50 > 2,000.0 nM` and low intrinsic relaxant activity (`0.21`) (`DOI:10.1016/S0960-894X(00)80437-0`).
- **PubChem BioAssays:** `2` total records, `0` flagged active (`> 2 µM` / low intrinsic efficacy).
- **CD38 (`CHEMBL4660`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL288006` (74.5% sim, same publication `DOI:10.1016/S0960-894X(00)80437-0`): Guinea pig trachealis relaxant `IC50 = 1,370.0 nM`, intrinsic activity `0.80`.
- **Series/Safety Risk:** The benzopyran-carbonitrile scaffold derives from cromakalim-like **K_ATP (ATP-sensitive potassium channel)** openers; off-target K_ATP channel opening causes vasodilation and hypotension (fall/syncope risk in elderly patients), while high lipophilicity (`alogp = 4.87`) warrants **hERG** and aqueous solubility screening. Note also the chiral center at the dihydrofuran phenyl carbon (racemic vs enantiopure behavior unknown).

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.615 kcal/mol`** (`conf1_kcal = -10.62 kcal/mol` on `4XJT`, `conf2_kcal = -10.61 kcal/mol` on `4XJS`), beating the `-10.48 kcal/mol` cutoff (`AUROC = 0.7128`, `EF10 = 2.46`).
- **Contacted Residues (`8` contacts, `1` polar):** `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, TRP125_A, TRP189_A, VAL185_A`—engaging key NAD⁺-site aromatic anchors **Trp125** and **Trp189**, **Glu146/Asp155/Asp156**, and `NA7402_A`.
- **Molecular Dynamics (37 °C OpenMM):** **`STABLE_BINDER`**, mean ligand RMSD = **`1.652 Å`**, mean protein-ligand interaction energy = **`-24.9 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **CD38 enzymatic `IC50`:** Recombinant human CD38 NAD⁺ hydrolase/cyclase assay (with kinetic solubility check and detergent control given `alogp = 4.87`).
2. **Ion-channel & cardiovascular counter-screen:** `hERG` and `K_ATP` (Kir6.1/SUR2B) patch-clamp at `1–10 µM`.
3. **ADMET baseline:** Kinetic PBS solubility, human/mouse microsomal stability, and CYP3A4/2C9/2D6 inhibition.
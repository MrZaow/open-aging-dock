# Scientific Audit Dossier: 15pgdh_CHEMBL43052 (`CHEMBL43052`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL43052` | PubChem `CID 10246060` | Catalog (`max_phase = null`)  
**SMILES:** `O=C(O)c1cccc(OCCC2c3ccccc3-c3ccccc32)c1`  
**InChIKey:** `SKCBYKRMSSBHMN-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL43052` is 3-[3-(9H-fluoren-9-yl)propoxy]benzoic acid (`C22H18O3`, `330.38 Da`), a clean, alert-free peripheral carboxylate (`-COOH`) scaffold showing strong 15-PGDH engagement (consensus Vina **`-10.459 kcal/mol`**, `9PFL` `-9.960`, `9PFM` `-10.958`; 37 °C OpenMM MD **`STABLE_BINDER`**, mean RMSD **`2.361 Å`**, interaction energy **`-38.19 kcal/mol`**), `QED = 0.7185`, `0` Ro5 violations, `0` ChEMBL structural alerts, and direct contact with catalytic **`SER138_A`**, `THR246_A`, `SER248_A`, and `NAD301_A`. Experimentally, its only ChEMBL/PubChem record is weak inhibition of TNF-alpha-induced human neutrophil adhesion (`IC50 = 31,000 nM`, PMID `7752189`), and all four `>=73%` structural cousins are similarly weak (`5.23–14.0 uM`). Notably, the ionizable benzoate (`-COO⁻` at physiological pH) favors peripheral tissue exposure over CNS entry. Because human 15-PGDH `IC50`, COX-1/2 selectivity, hERG, and CYP450 profiling have not yet been performed, it is classified as **UNCERTAIN_NEEDS_DATA** as a clean priority candidate for enzymatic testing.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL43052`):
- **Formula / MW:** `C22H18O3`, `330.38 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.97`, `PSA = 46.53 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 2`, `Rotatable bonds = 5`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations (borderline `ALogP = 4.97`), `QED = 0.7185` (ChEMBL `0.72`), `NP-likeness = -0.36`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **Peripheral Restriction Note:** Despite `PSA = 46.53 Å²`, the carboxylic acid (`-COOH` -> `-COO⁻` at pH 7.4) provides peripheral restriction (low BBB penetration) advantageous for skeletal muscle/tissue 15-PGDH inhibition while reducing CNS exposure.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL43052` / `CID 10246060`)
One ChEMBL bioactivity record exists from Document `CHEMBL1128354` (*J. Med. Chem.* 1995, PMID `7752189`):
- **Human TNF-alpha-activated neutrophil adhesion (`CHEMBL372`, `Homo sapiens`):** **`IC50 = 31,000 nM`** (`31.0 uM`, `pChEMBL = 4.51`, assay `CHEMBL702581`) — >300-fold weaker than the `100 nM` off-target cutoff.
- **PubChem BioAssays:** `1` record under `CID 10246060` (matching PMID `7752189`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
All four nearest analogs from `CHEMBL1128354` (PMID `7752189`) show only mid-micromolar neutrophil-adhesion inhibition (`5.23–14.0 uM`, zero `<100 nM` off-targets):
- `CHEMBL296311` (`87.5%` sim): `IC50 = 5,230 nM` (`5.23 uM`)
- `CHEMBL43492` (`89.7%` sim): `IC50 = 6,600 nM` (`6.6 uM`)
- `CHEMBL296217` (`89.7%` sim): `IC50 = 13,800 nM` (`13.8 uM`)
- `CHEMBL47195` (`73.2%` sim): `IC50 = 14,000 nM` (`14.0 uM`)

### 3.3 Safety & Data Gaps
No hERG, CYP450, COX-1/COX-2 (crucial because lipophilic benzoic acids can inhibit COX/prostaglandin synthesis or glucuronidate via acyl-glucuronide formation), or cytotoxicity records exist.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.459 kcal/mol`** (`9PFL`: `-9.960 kcal/mol`, `9PFM`: `-10.958 kcal/mol`), passing the `-9.74 kcal/mol` cutoff (`max_tanimoto = 0.2462`).
- **Contacted Residues (`13` contacts, `1` polar):** `GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A, THR246_A` — directly engaging catalytic **`SER138_A`** and cofactor **`NAD301_A`**.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`2.361 Å`**, strong mean interaction energy **`-38.19 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50` (48h biochemical assay)** with recombinant HPGD, PGE2, NAD⁺, and 0.01% Triton X-100 detergent control.
2. **Human COX-1 and COX-2 `IC50` counter-screen** (critical to verify no suppression of PGE2 biosynthesis).
3. **hERG, CYP2C9/3A4, kinetic solubility, and hepatocyte acyl-glucuronidation stability** profiling (`ALogP = 4.97` `-COOH`).

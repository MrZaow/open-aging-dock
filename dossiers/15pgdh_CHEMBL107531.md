# Scientific Audit Dossier: 15pgdh_CHEMBL107531 (`CHEMBL107531`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL107531` | PubChem `CID 10063698` | Catalog (`max_phase = null`)  
**SMILES:** `CC1(C)CC(NC(=O)Nc2ccccc2)c2cc(C#N)ccc21`  
**InChIKey:** `ZDCYUKJSHYEXLY-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL107531` is a compact cyanodimethylindanyl-phenylurea (`C19H19N3O`, `305.38 Da`) showing strong computational engagement of the human 15-PGDH catalytic site (consensus Vina **`-11.154 kcal/mol`**, `1.414 kcal/mol` stronger than the `-9.74 kcal/mol` pearl cutoff; 37 °C OpenMM MD **`STABLE_BINDER`**, mean RMSD **`1.135 Å`**, mean interaction energy **`-26.62 kcal/mol`**), high QED (`0.8769`), zero ChEMBL structural alerts, and high 2D novelty (`max_tanimoto = 0.1923`). However, experimental profiling is restricted to three non-human cardiovascular records (`Rattus norvegicus` anti-ischemic and vasorelaxant assays, PMID `8568821`, plus `CHEMBL305347` at 100% 2D similarity in PMID `7783128` showing a ChEMBL unit discrepancy between `mM` and `uM`). With zero human 15-PGDH enzymatic data, zero hERG/CYP/tox profiling, and potential K_ATP channel/vasorelaxant pharmacology (`1.3 uM` vs `1.3 mM`), the candidate is classified as **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL107531`):
- **Formula / MW:** `C19H19N3O`, `305.38 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.10`, `PSA = 64.92 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 2`, `Rotatable bonds = 2`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.8769` (ChEMBL `0.88`), `NP-likeness = -1.06`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **BBB / Tissue Exposure Note:** With `PSA = 64.92 Å²`, `MW = 305.38`, and `ALogP = 4.10`, passive CNS permeability is likely high; peripheral tissue selectivity (e.g., skeletal muscle vs. brain) would require PK profiling if active on 15-PGDH.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL107531` / `CID 10063698`)
Three ChEMBL bioactivity records exist (all from Document `CHEMBL1129296`, *J. Med. Chem.* 1996, PMID `8568821`):
- **Rat global ischemic heart (`CHEMBL376`, `Rattus norvegicus`):** Anti-ischemic potency (25% increase in time to contracture) `EC25 = 9.4 mM` (assay `CHEMBL778173`).
- **Rat aorta (`CHEMBL376`, `Rattus norvegicus`):** Vasorelaxant inhibition of methoxamine-contracted rat aorta `IC50 = 1.3 mM` (`1,300,000 nM`, assay `CHEMBL872032`).
- **Selectivity Ratio (`CHEMBL612545`):** Anti-ischemic / vasorelaxant `Ratio = 7.2` (assay `CHEMBL850893`).
- **PubChem BioAssays:** `3` assay records associated with `CID 10063698` (none indicating active human off-target <100 nM).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousin (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL305347` (`100%` 2D similarity, stereoisomer/duplicate entry):** Tested in the preceding publication (`CHEMBL1128384`, PMID `7783128`) with identical rat anti-ischemic / vasorelaxant assays but recorded in micromolar units: `EC25 = 9.4 uM` (anti-ischemic), `IC50 = 1,300 nM` (`1.3 uM`, vasorelaxant), `Ratio = 7.2`. This indicates a ChEMBL unit curation discrepancy (`uM` vs `mM`) in `CHEMBL1129296` and suggests low-micromolar (`~1.3 uM`) vasorelaxant / K_ATP-related activity rather than millimolar inertness, though still >100 nM.

### 3.3 Safety & Data Gaps
- No verified off-targets `< 100 nM` in ChEMBL or PubChem.
- No experimental records for **hERG**, **CYP450** isoforms, **COX-1/COX-2** (important to confirm no PGE2 synthesis antagonism), cytotoxicity, or Ames mutagenicity.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-11.154 kcal/mol`** (`9PFL`: **`-10.946 kcal/mol`**, `9PFM`: **`-11.362 kcal/mol`**; spread `0.416 kcal/mol`), clearly passing the `-9.74 kcal/mol` pearl cutoff (target benchmark `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`16` contacts, `1` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A`. Engages the NAD⁺ cofactor (`NAD301_A`) and core hydrophobic/polar pocket wall (`GLN148_A`, `GLY184_A`, `ASN95_A`, `ALA140_A`, `LEU139_A`, `MET143_A`), though catalytic `TYR151_A` and `SER138_A` are not in the top 10 reported contacts.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`1.135 Å`**, mean interaction energy **`-26.62 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50` assay** (NAD⁺-dependent oxidation of PGE2, with detergent control).
2. **hERG, CYP3A4/2D6, and K_ATP/vasorelaxation counter-screen** to clarify the `1.3 uM` vs `1.3 mM` rat aorta discrepancy and check cardiovascular safety.
3. **COX-1/COX-2 counter-screen** to ensure net tissue PGE2 elevation without prostaglandin synthesis inhibition.

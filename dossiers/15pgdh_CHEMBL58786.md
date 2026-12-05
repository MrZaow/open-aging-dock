# Scientific Audit Dossier: 15pgdh_CHEMBL58786 (`CHEMBL58786`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL58786` | PubChem `CID 135987661` | Catalog (`max_phase = null`)  
**SMILES:** `Cc1cc(-c2cc(-c3ccccc3)cc(N3CCCC3)n2)ccc1O`  
**InChIKey:** `URLFXMFCXRJZKX-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL58786` is a 2-methyl-4-[4-phenyl-6-(pyrrolidin-1-yl)pyridin-2-yl]phenol (`C22H22N2O`, `330.43 Da`) demonstrating strong computational engagement of 15-PGDH (consensus Vina **`-10.628 kcal/mol`**, `9PFL` `-10.585`, `9PFM` `-10.670`; 37 °C OpenMM MD **`STABLE_BINDER`**, tight mean RMSD **`1.036 Å`**, mean interaction energy **`-32.96 kcal/mol`**), zero ChEMBL structural alerts, and `QED = 0.7315`. In ChEMBL, `CHEMBL58786` was tested against human estrogen receptors ER-alpha and ER-beta and found **inactive at `10 uM`** (PMID `11459665`). However, its 71.2% similarity cousin `CHEMBL58714` from the same series is a **`20 nM` ER-alpha / `110 nM` ER-beta** ligand, and `CHEMBL58786` has `ALogP = 5.03` (1 Ro5 violation), low `PSA = 36.36 Å²`, and **zero** experimental 15-PGDH, hERG, CYP, or toxicity data. It is therefore assigned **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL58786`):
- **Formula / MW:** `C22H22N2O`, `330.43 Da`
- **Lipophilicity / Polarity:** `ALogP = 5.03`, `PSA = 36.36 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 3`, `Aromatic rings = 3`
- **Drug-likeness:** `1` Lipinski Ro5 violation (`ALogP > 5`), `QED = 0.7315` (ChEMBL `0.73`), `NP-likeness = -0.79`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **ADMET / BBB Implications:** High lipophilicity (`ALogP = 5.03`) combined with low polar surface area (`36.36 Å²`) predicts strong passive BBB penetration, high plasma protein binding, potential CYP metabolism, and phenolic glucuronidation clearance.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL58786` / `CID 135987661`)
Two ChEMBL bioactivity records exist, both from Document `CHEMBL1133877` (*Bioorg. Med. Chem. Lett.* 2001, PMID `11459665`):
- **Human Estrogen Receptor alpha (`CHEMBL206`, `Homo sapiens`):** **Inactive** at `10^-5 M` (`10 uM`, `[3H]17-beta-estradiol` SPA displacement, assay `CHEMBL682297`).
- **Human Estrogen Receptor beta (`CHEMBL242`, `Homo sapiens`):** **Inactive** at `10^-5 M` (`10 uM`, `[3H]17-beta-estradiol` SPA displacement, assay `CHEMBL677220`).
- **PubChem BioAssays:** `2` records under `CID 135987661` (corresponding to the ER-alpha/ER-beta assays; no active off-target `< 100 nM`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousin (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL58714` (`71.2%` similarity, `CHEMBL1133877`, PMID `11459665`):** Potent estrogen receptor ligand with **`ER-alpha Ki = 20.0 nM`** and **`ER-beta Ki = 110.0 nM`**. Although the ortho-methyl / pyrrolidinyl substitution in `CHEMBL58786` abolishes ER binding at `10 uM`, broader nuclear receptor selectivity (AR, PR, ERR, PPAR) and metabolic dealkylation of the pyrrolidine remain untested.

### 3.3 Safety & Data Gaps
- No verified off-targets `< 100 nM` on `CHEMBL58786` itself.
- Zero data for **hERG**, **CYP450** inhibition, **COX-1/COX-2**, aqueous solubility, or hepatic microsomal stability.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.628 kcal/mol`** (`9PFL`: `-10.585 kcal/mol`, `9PFM`: `-10.670 kcal/mol`), beating the `-9.74 kcal/mol` cutoff by `0.888 kcal/mol` (`max_tanimoto = 0.2344`).
- **Contacted Residues (`15` contacts, `1` polar):** `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A`. Anchors deeply in the hydrophobic subpocket adjacent to `NAD301_A` and `PHE185_A`/`GLN148_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, remarkably low mean RMSD **`1.036 Å`**, mean interaction energy **`-32.96 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (recombinant HPGD assay with PGE2 substrate and NAD⁺).
2. **hERG, CYP3A4/2C9/2D6, and aqueous kinetic solubility** profiling (critical given `ALogP = 5.03`).
3. **Nuclear receptor / COX counter-screen** (`ER-alpha/beta` confirmation, `COX-1/2`) and hepatocyte metabolite ID to ensure no active ER-binding metabolite forms *in vivo*.

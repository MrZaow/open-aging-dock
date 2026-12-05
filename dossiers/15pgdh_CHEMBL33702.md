# Scientific Audit Dossier: 15pgdh_CHEMBL33702 (`CHEMBL33702`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL33702` | PubChem `CID 13626860` | Catalog (`max_phase = null`)  
**SMILES:** `N#CCCNC(=O)c1cccc(OCc2ccc3ccccc3c2)c1`  
**InChIKey:** `LVXSIERPTSFJBN-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL33702` is `N-(2-cyanoethyl)-3-(naphthalen-2-ylmethoxy)benzamide` (`C21H18N2O2`, `330.39 Da`), exhibiting strong computational 15-PGDH binding (consensus Vina **`-10.413 kcal/mol`**, `9PFL` `-10.615`, `9PFM` `-10.212`; 37 °C OpenMM MD **`STABLE_BINDER`**, RMSD **`2.503 Å`**, interaction energy **`-36.39 kcal/mol`**), `17` contacts with `4` polar contacts, `0` Ro5 violations, and `QED = 0.6933`. Experimentally, it was screened only once in ChEMBL/PubChem (`PMID 3090264`, *J. Med. Chem.* 1986) and showed `< 50%` inhibition of rat PMN 5-lipoxygenase (`5-LOX`) at `10 uM`, while close cousins (`CHEMBL284824`, `CHEMBL34284`) showed only weak micromolar 5-LOX (`29.5 uM`) and `< 50%` cyclooxygenase (`COX`) inhibition. It carries two chain-flexibility alerts (`Dundee Aliphatic long chain 63`, `MLSMR Long aliphatic chain 1040`) and lacks any human 15-PGDH, COX-1/2, hERG, or CYP data, warranting **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL33702`):
- **Formula / MW:** `C21H18N2O2`, `330.39 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.06`, `PSA = 62.12 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 6`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6933` (ChEMBL `0.69`), `NP-likeness = -1.18`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`2` ChEMBL alerts):**
  1. `Dundee` **`Aliphatic long chain`** (`alert_id: 63`, priority `4`, SMARTS `[R0;D2][R0;D2][R0;D2][R0;D2]`)
  2. `MLSMR` **`Long aliphatic chain`** (`alert_id: 1040`, priority `3`) — triggered by the flexible `NC(=O)CCCN` / ether linker rather than a reactive electrophile.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL33702` / `CID 13626860`)
One ChEMBL/PubChem record (`CHEMBL1123502`, PMID `3090264`, *J. Med. Chem.* 1986):
- **Rat 5-Lipoxygenase (`CHEMBL312`, `Rattus norvegicus` PMN):** `Inhibition < 50.0%` at `10 uM` (assay `CHEMBL620840` / PubChem `AID 7116`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL34284` (`74.0%` sim, PMID `3090264`):** Rat 5-LOX `< 50%` at `10 uM`; CysLT receptor `10%`.
- **`CHEMBL284824` (`71.2%` sim, PMID `3090264`):** Rat 5-LOX `IC50 = 29,500 nM` (`29.5 uM`); Cyclooxygenase (`CHEMBL2095157`) `< 50%`; CysLT receptor `-12%`.
No `< 100 nM` off-targets exist across the tested series.

### 3.3 Safety & Data Gaps
Zero data for human **15-PGDH**, **COX-1/COX-2** (essential to confirm PGE2 preservation), **hERG**, **CYP450**, or **metabolic stability** (potential CYP oxidation of the naphthalene ring or nitrile/amide hydrolysis).

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.413 kcal/mol`** (`9PFL`: `-10.615 kcal/mol`, `9PFM`: `-10.212 kcal/mol`), beating the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`17` contacts, `4` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD `2.503 Å`, strong mean interaction energy `-36.39 kcal/mol`.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (recombinant HPGD + PGE2 + NAD⁺, detergent control).
2. **Human COX-1 / COX-2 / 5-LOX `IC50`** counter-screen to ensure no eicosanoid synthesis inhibition.
3. **hERG, CYP3A4/2D6, and human hepatocyte metabolic stability** (`ALogP = 4.06`, naphthalene + cyanoethyl amide).

# Scientific Audit Dossier: 15pgdh_CHEMBL3310753 (`CHEMBL3310753`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL3310753` | PubChem `CID 118706772` | Catalog (`max_phase = null`)  
**SMILES:** `OC1(c2ccccc2)CCCn2nc(COc3ccccc3)cc21`  
**InChIKey:** `WCGQJQRQKIKLGY-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL3310753` is a 2-(phenoxymethyl)-4-phenyl-5,6-dihydro-4H-pyrrolo[1,2-b]pyrazol-4-ol (`C20H20N2O2`, `320.39 Da`) that scores `-10.366 kcal/mol` in Vina ensemble docking (`9PFL` `-10.694`, `9PFM` `-10.037`) with high drug-likeness (`QED = 0.8003`, `0` Ro5 violations), `0` ChEMBL structural alerts, and high 2D novelty (`max_tanimoto = 0.2239`). However, in 37 °C OpenMM molecular dynamics it fails pose retention as **`UNSTABLE_EJECTED`** (mean ligand RMSD **`4.538 Å`**, interaction energy `-31.57 kcal/mol`). Experimentally, its only ChEMBL/PubChem activity is weak-to-moderate positive allosteric modulation of rat metabotropic glutamate receptor 5 (`mGlu5`, `CHEMBL2564`, `EC50 = 1,199–1,202 nM`, `49%` efficacy, PMID `24961642`), with zero `>=70%` cousins and zero human 15-PGDH, hERG, or CYP data. Due to MD ejection (`4.538 Å`) and missing biochemical/safety data, **UNCERTAIN_NEEDS_DATA** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL3310753`):
- **Formula / MW:** `C20H20N2O2`, `320.39 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.49`, `PSA = 47.28 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 4`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.8003` (ChEMBL `0.80`), `NP-likeness = -0.40`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **Chemical / PK Note:** Benign tertiary benzylic alcohol (`47.28 Å²` PSA, `ALogP = 3.49`) favors CNS penetration (consistent with its mGlu5 PAM CNS discovery origin) rather than peripheral skeletal muscle selectivity.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL3310753` / `CID 118706772`)
Three ChEMBL records exist from Document `CHEMBL3351812` (*Bioorg. Med. Chem. Lett.* 2014, PMID `24961642`):
- **Rat Metabotropic Glutamate Receptor 5 (`mGlu5`, `CHEMBL2564`, `Rattus norvegicus`):** Positive allosteric modulation in HEK293 cells with **`EC50 = 1,199.0 nM`** (`pEC50 = 5.92`, `1,202.26 nM` standardized) and partial efficacy **`49.0%`** relative to glutamate (assays `CHEMBL3374988`, `CHEMBL3374989`; PubChem `AID 1180976`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
`0` ChEMBL molecules share `>= 70%` Tanimoto similarity.

### 3.3 Safety & Data Gaps
No off-targets `< 100 nM` are documented (`mGlu5 EC50 = 1.2 uM`), and there are zero records for **hERG**, **CYP450**, **COX-1/2**, or human **mGlu5**. However, `UNSTABLE_EJECTED` MD (`4.538 Å`) indicates weak kinetic residence in the 15-PGDH pocket.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.366 kcal/mol`** (`9PFL`: `-10.694 kcal/mol`, `9PFM`: `-10.037 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`15` contacts, `2` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`UNSTABLE_EJECTED`**, high mean ligand RMSD **`4.538 Å`** (interaction energy `-31.57 kcal/mol`), signaling ligand dissociation/instability in explicit-solvent dynamics.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (low-priority screen given `UNSTABLE_EJECTED` MD `4.538 Å`).
2. **Human mGlu5 PAM/NAM counter-screen** (`EC50/IC50`) and **hERG / CYP3A4** profiling if 15-PGDH activity is observed.

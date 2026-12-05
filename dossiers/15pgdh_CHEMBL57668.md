# Scientific Audit Dossier: 15pgdh_CHEMBL57668 (`CHEMBL57668`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL57668` | Catalog (`max_phase = null`)  
**SMILES:** `c1ccc(CN[C@H]2CC[C@H](c3c[nH]c4ccccc43)CC2)cc1`  
**InChIKey:** `CVIYUDXPBSTXOK-IYARVYRRSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL57668` is the *cis* diastereomer of `CHEMBL56570` (`C21H24N2`, `304.44 Da`) and demonstrates strong computational 15-PGDH engagement (consensus Vina **`-10.489 kcal/mol`**, `9PFL` `-10.413`, `9PFM` `-10.565`; 37 °C OpenMM MD **`STABLE_BINDER`**, mean RMSD **`1.255 Å`**, interaction energy **`-41.50 kcal/mol`**) with `0` ChEMBL structural alerts and high novelty (`max_tanimoto = 0.1714`). However, unlike its diastereomer (`SERT Ki = 855 nM`), `CHEMBL57668` displays near-cutoff **`107.0 nM`** rat serotonin transporter (`SERT`) binding (`pChEMBL = 6.97`) and **`64.0%`** rat alpha-1 adrenergic receptor inhibition at `1 uM` (PMID `11459653`), within a `16–21 nM` SERT series (`CHEMBL56102`, `CHEMBL293508`). With `ALogP = 4.98`, `PSA = 27.82 Å²`, and zero 15-PGDH, hERG, or human safety data, it is classified as **UNCERTAIN_NEEDS_DATA** with high CNS/cardiovascular off-target risk.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL57668`):
- **Formula / MW:** `C21H24N2`, `304.44 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.98`, `PSA = 27.82 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 1`, `Rotatable bonds = 4`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations (borderline `ALogP = 4.98`), `QED = 0.6984` (ChEMBL `0.70`), `NP-likeness = -0.40`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **BBB / hERG Profile:** Low `PSA = 27.82 Å²`, `ALogP = 4.98`, and a basic secondary benzylamine flanking hydrophobic indole/phenyl rings confer high passive BBB permeability and potential hERG K⁺ channel blockade risk.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL57668`)
Three ChEMBL records exist, all from Document `CHEMBL1134143` (*Bioorg. Med. Chem. Lett.* 2001, PMID `11459653`):
- **Rat Serotonin Transporter (`CHEMBL313`, `Rattus norvegicus`):** **`Ki = 107.0 nM`** (`pChEMBL = 6.97`, rat cortical membranes, assay `CHEMBL809427`) — just above the `100 nM` threshold.
- **Rat Alpha-1 Adrenergic Receptor (`CHEMBL1907610`, `Rattus norvegicus`):** **`64.0%` inhibition at `1 uM`** (`[3H]prazosin`, assay `CHEMBL644603`), implying sub-micromolar alpha-1 antagonism and orthostatic hypotension / fall risk in older adults.
- **Human 5-HT1A Receptor (`CHEMBL214`, `Homo sapiens`):** `32.0%` inhibition (`[3H]8-OH-DPAT`, CHO cells, assay `CHEMBL616030`).
- **PubChem / 15-PGDH:** `0` PubChem CID/assay records; `0` 15-PGDH (`CHEMBL1293255`) records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL56570` (`100%` 2D sim, diastereomer):** SERT `Ki = 855.0 nM`; 5-HT1A `0%`; alpha-1 `21%` at `1 uM`.
- **`CHEMBL56102` (`73.9%` sim):** SERT `Ki = 16.0 nM`; 5-HT1A `11%`; alpha-1 `8%`.
- **`CHEMBL293508` (`73.9%` sim):** SERT `Ki = 21.0 nM`; 5-HT1A `3%`; alpha-1 `9%`.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.489 kcal/mol`** (`9PFL`: `-10.413 kcal/mol`, `9PFM`: `-10.565 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`14` contacts, `1` polar):** `ALA140_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU191_A, MET143_A, MET213_A, NAD301_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`1.255 Å`**, very strong mean interaction energy **`-41.50 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** to confirm direct target inhibition.
2. **Human SERT `Ki`, alpha-1A/1B/1D adrenergic `Ki`, and hERG patch-clamp `IC50`** to quantify clinical off-target margins.
3. **Peripheralization SAR** (adding polar/anionic `-COO⁻` functionality) to abolish CNS SERT/alpha-1 and hERG binding if 15-PGDH activity is verified.

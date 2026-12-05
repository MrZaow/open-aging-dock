# Scientific Audit Dossier: 15pgdh_CHEMBL56570 (`CHEMBL56570`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL56570` | Catalog (`max_phase = null`)  
**SMILES:** `c1ccc(CN[C@H]2CC[C@@H](c3c[nH]c4ccccc43)CC2)cc1`  
**InChIKey:** `CVIYUDXPBSTXOK-HDICACEKSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL56570` is a 4-(1H-indol-3-yl)-N-benzylcyclohexanamine diastereomer (`C21H24N2`, `304.44 Da`) that achieves strong computational binding to 15-PGDH (consensus Vina **`-10.712 kcal/mol`**, `9PFL` `-10.705`, `9PFM` `-10.718`; 37 °C OpenMM MD **`STABLE_BINDER`**, mean RMSD **`2.229 Å`**, interaction energy **`-33.11 kcal/mol`**), zero ChEMBL structural alerts, and high novelty (`max_tanimoto = 0.1714`). Experimentally, it shows modest rat serotonin transporter (`SERT`) binding (`Ki = 855 nM`, PMID `11459653`) and weak/null 5-HT1A (`0%`) and alpha-1 adrenergic (`21%` at 1 uM) activity. However, its stereoisomer `CHEMBL57668` (`100%` 2D similarity) inhibits SERT at `Ki = 107 nM` and alpha-1 at `64%` (`1 uM`), close analogs hit SERT at `16–21 nM`, and its physicochemical profile (`ALogP = 4.98`, `PSA = 27.82 Å²`, basic secondary amine) implies high CNS penetration and potential hERG liability. Because direct off-targets are `> 100 nM` (`855 nM`) and no 15-PGDH, hERG, or CYP data exist, it is classified as **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL56570`):
- **Formula / MW:** `C21H24N2`, `304.44 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.98`, `PSA = 27.82 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 1`, `Rotatable bonds = 4`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations (borderline `ALogP = 4.98`), `QED = 0.6984` (ChEMBL `0.70`), `NP-likeness = -0.40`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **CNS / hERG Risk Profile:** Very low `PSA = 27.82 Å²`, `ALogP = 4.98`, and a basic secondary benzylamine flanking two aromatic/indolyl hydrophobic rings create classic CNS-penetrant BBB permeability and hERG potassium channel pharmacophore risk.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL56570`)
Three ChEMBL records exist, all from Document `CHEMBL1134143` (*Bioorg. Med. Chem. Lett.* 2001, PMID `11459653`):
- **Rat Serotonin Transporter (`CHEMBL313`, `Rattus norvegicus`):** `Ki = 855.0 nM` (`pChEMBL = 6.07`, rat cortical membranes `[3H]paroxetine/SERT`, assay `CHEMBL809427`).
- **Human 5-HT1A Receptor (`CHEMBL214`, `Homo sapiens`):** `0.0%` inhibition (`[3H]8-OH-DPAT`, CHO cells, assay `CHEMBL616030`).
- **Rat Alpha-1 Adrenergic Receptor (`CHEMBL1907610`, `Rattus norvegicus`):** `21.0%` inhibition at `1 uM` (`[3H]prazosin`, assay `CHEMBL644603`).
- **PubChem / 15-PGDH:** `0` PubChem CID/assay records; `0` 15-PGDH (`CHEMBL1293255`) experimental records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
All three nearest neighbors from `CHEMBL1134143` (PMID `11459653`) show substantially stronger monoaminergic off-target pharmacology:
- **`CHEMBL57668` (`100%` 2D sim, diastereomer):** SERT `Ki = 107.0 nM`; 5-HT1A `32.0%`; alpha-1 adrenergic `64.0%` at `1 uM`.
- **`CHEMBL56102` (`73.9%` sim):** SERT `Ki = 16.0 nM`; 5-HT1A `11.0%`; alpha-1 `8.0%`.
- **`CHEMBL293508` (`73.9%` sim):** SERT `Ki = 21.0 nM`; 5-HT1A `3.0%`; alpha-1 `9.0%`.
Thus, `CHEMBL56570` sits directly inside a `16–107 nM` CNS SERT/alpha-1 series, where stereochemical inversion or minor N-alkylation restores potent serotonergic/adrenergic activity.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.712 kcal/mol`** (`9PFL`: `-10.705 kcal/mol`, `9PFM`: `-10.718 kcal/mol`), passing the `-9.74 kcal/mol` cutoff with minimal pose spread (`0.013 kcal/mol`).
- **Contacted Residues (`16` contacts, `1` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`2.229 Å`**, strong mean interaction energy **`-33.11 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** to test whether the indole-cyclohexylamine scaffold inhibits 15-PGDH directly.
2. **Human SERT, alpha-1A/1B/1D adrenergic, and hERG patch-clamp** counter-screens (essential given `ALogP 4.98`, `PSA 27.82 Å²`, and the `107 nM` diastereomer `CHEMBL57668`).
3. **Peripheral polar analog design** (introducing `-COO⁻` or polar H-bond donors to reduce BBB penetration and hERG/SERT binding) if enzymatic 15-PGDH activity is confirmed.

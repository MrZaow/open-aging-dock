<!-- task_key=pk_cmax_audit:cd38_BROAD_01724 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ETP-46464 -> CD38 (`cd38_BROAD_01724`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical kinase tool compound (`CHEMBL3334621`, InChIKey `DPLMXAYKJZOTKO-UHFFFAOYSA-N`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC or ClinicalTrials.gov.
- **Physicochemical Liabilities**: `MW 470.53`, **`ALogP = 7.04`** (`1` Ro5 violation), `PSA = 79.11 Å²`, `HBA = 5`, `HBD = 0`, **`QED = 0.28`**—predicting poor aqueous solubility and high nonspecific binding.

## 2. ChEMBL Potency, DDR Toxicity, and Safety Blockers
- **ChEMBL (`CHEMBL3334621`)**: `21` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `CD38` bioactivity** (docking `-11.268 kcal/mol`, `STABLE_BINDER`, `RMSD 0.985 Å`) and zero `hERG` records.
- **Verified Sub-Nanomolar/Nanomolar PIKK Off-Targets**:
  - **`mTOR` (`CHEMBL2842`)**: **`IC50 = 0.6 nM`** (`pChEMBL = 9.22`, `PMID:24893124`).
  - **`ATR` (`CHEMBL5024`)**: **`IC50 = 14.0 nM`** (`pChEMBL = 7.85`, `PMID:24893124`).
  - **`DNA-PKcs` (`CHEMBL3142`)**: **`IC50 = 36.0 nM`** (`pChEMBL = 7.44`, `PMID:37438997`).
  - **`PI3Kα` (`CHEMBL4005`)**: `IC50 = 170.0 nM` (`pChEMBL = 6.77`, `PMID:37438997`); **`ATM` (`CHEMBL3797`)**: `IC50 = 545.0 nM` (`pChEMBL = 6.26`).
- **Safety Blockers**: Pharmacological `ATR` inhibition generates **replication stress, chromosomal breakage, genomic instability, and cytotoxicity** (`PMID:21552262`, `PMID:25560806`), disrupts cytokinetic abscission (`PMID:35754741`), and impairs nuclear envelope integrity (`PMID:40983686`), while concurrent `0.6 nM mTOR` and `36 nM DNA-PK` blockade compromises DSB repair and immune/metabolic homeostasis.

## 3. Audit Conclusion
- `0.6 nM` mTOR / `14 nM` ATR / `36 nM` DNA-PK inhibition driving replication stress and DNA repair failure, `ALogP 7.04` (`QED 0.28`), and zero human PK enforce `PK_SAFETY_BLOCK`.
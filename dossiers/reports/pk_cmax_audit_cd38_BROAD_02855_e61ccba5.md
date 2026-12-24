<!-- task_key=pk_cmax_audit:cd38_BROAD_02855 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MM-11253 (`MM11253`) -> CD38 (`cd38_BROAD_02855`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical tool compound (`CHEMBL3786184`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF/BBB PK** exist in EuropePMC or ClinicalTrials.gov. EuropePMC returned only sparse *in vitro* studies using MM-11253 as an RARγ antagonist probe (`PMID:32158187`, `PMID:31957262`).
- **Physicochemical Liabilities**: `MW 462.68`, **`ALogP = 7.57`** (`1` Ro5 violation), `PSA = 37.30 Å²`, `HBA = 3`, `HBD = 1`, `QED = 0.44`—extreme lipophilicity predicting negligible aqueous solubility and severe plasma/adipose sequestration.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL3786184`)**: Only `9` bioactivity records exist (`black_box_warning=0`, `withdrawn_flag=false`); **zero `CD38` bioactivity** (docking `-11.704 kcal/mol`, `STABLE_BINDER`, `RMSD 1.282 Å`) and zero `hERG` records.
- **Verified Potencies (`PMID:26918322`)**:
  - **`CYP26A1` (`CHEMBL5141`, human)**: **`IC50 = 60.0 nM`** (`pChEMBL = 7.22`, retinoic acid hydroxylase inhibition).
  - **`CYP26B1` (`CHEMBL3713687`, human)**: `IC50 = 1,030.0 nM` (`pChEMBL = 5.99`).
- **Off-Target Biology**: Blocks endogenous retinoic acid clearance via `CYP26A1` while antagonizing `RARγ` (`PMID:32158187`), risking tissue retinoid imbalance and mood/neurogenesis perturbation (`PMID:39242924`).

## 3. Audit Conclusion
- Preclinical RARγ/CYP26A1 probe with `ALogP 7.57`, zero human PK, zero clinical trials, and zero `CD38` bioactivity (`PK_LOW_EXPOSURE`).
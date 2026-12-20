<!-- task_key=pk_cmax_audit:rock2_CHEMBL3989827 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Befiperide -> ROCK2 (`rock2_CHEMBL3989827`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK Gaps
- **Development Status**: Legacy investigational INN (`Befiperide`, `Befiperida`, `CHEMBL3989827`, PubChem `CID 182859`, CAS `100927-14-8`, `UNII-Q6353VLJ8E`) flagged `max_phase=2.0` in ChEMBL with `oral=false`, `parenteral=false`, and `first_approval=None`. OpenFDA returned not found.
- **Human PK Data Availability**: Exhaustive live queries across EuropePMC (`"befiperide"`, `"befiperida"`, `"befiperidum"`, `"100927-14-8"`, `"Q6353VLJ8E"`) and ClinicalTrials.gov v2 returned **`0` publications and `0` clinical trials**. Consequently, **human clinical dose, oral `%F`, total and unbound plasma `Cmax`, `fu`/protein binding, `t1/2`, clearance, and CSF/BBB PK are completely unpublished** and unavailable in public registries.
- **Physicochemical Profile**: `MW 405.54`, `ALogP 4.45`, `PSA 39.93 Å²`, `HBD 0`, `0` Ro5 violations, `QED 0.61`. While lipophilic/low-PSA descriptors suggest theoretical passive permeability, no experimental DMPK or human PK exists.

## 2. ChEMBL Properties and Target Data
- **ChEMBL (`CHEMBL3989827`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` bioactivity records**, `0` mechanism-of-action records, `0` drug indications, `0` drug warnings, and `0` literature document links.
- **ROCK2 Evidence**: Zero experimental `ROCK2` potency data; virtual docking `-10.175 kcal/mol` only (`md_verdict: null`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`ctgov_all total=0`, `ctgov_aging total=0`).
- **Conclusion**: Complete absence of human dosing, PK (`%F`, `Cmax`, `fu`, `t1/2`), CSF data, and experimental pharmacology across all queried live APIs enforces `PK_LOW_EXPOSURE`.
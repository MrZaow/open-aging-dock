<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314442 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sitagliptin Fenilalanil -> ROCK2 (`rock2_CHEMBL5314442`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK Gaps
- **Development Status**: Unapproved WHO INN compound (`Sitagliptin fenilalanil`, `Sitagliptina fenilalanilo`, `CHEMBL5314442`, PubChem `CID 164886617`, CAS `1339955-03-1`, `UNII-LR99Q6X62V`) flagged `max_phase=2.0` in ChEMBL with `oral=false`, `parenteral=false`, and `first_approval=None`. OpenFDA returned not found.
- **Human PK Data Availability**: Exhaustive queries across EuropePMC (`"sitagliptin fenilalanil"`, `"sitagliptin phenylalanine"`, `"1339955-03-1"`, `"LR99Q6X62V"`) and ClinicalTrials.gov v2 returned **`0` publications and `0` clinical trials**. Accordingly, **human clinical dose, oral `%F`, total/unbound plasma `Cmax`, `fu`, `t1/2`, clearance, and CSF/BBB PK are completely unpublished**.
- **Physicochemical Profile**: `MW 554.50` (`1` Ro5 violation `MW > 500`), `ALogP 2.74`, **`PSA 106.14 Å²`**, `HBD 2`, `QED 0.33`. Elevated MW and polar surface area disfavor passive BBB penetration.

## 2. ChEMBL Properties and Target Data
- **ChEMBL (`CHEMBL5314442`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` bioactivity records**, `0` mechanism records, `0` drug indications, `0` drug warnings, and `0` document links.
- **ROCK2 Evidence**: Zero experimental `ROCK2` bioactivity; virtual docking `-10.424 kcal/mol` only (`md_verdict: null`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`ctgov_all total=0`, `ctgov_aging total=0`).
- **Conclusion**: Complete absence of human clinical dosing, PK (`%F`, `Cmax`, `fu`, `t1/2`), CSF data, and experimental target bioactivity enforces `PK_LOW_EXPOSURE`.
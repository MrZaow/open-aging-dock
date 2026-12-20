<!-- task_key=pk_cmax_audit:rock2_CHEMBL220808 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sarizotan -> ROCK2 (`rock2_CHEMBL220808`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK
- **Clinical Development & Regimen**: Unapproved, failed Phase 3 oral neuropsychiatric candidate (`EMD-77697`, `CHEMBL220808`, `max_phase=3.0`, OpenFDA not found). Dosed orally at `1 mg` BID (`NCT00105508`) and `2–10 mg/day` BID (`NCT00105521`) in Parkinson's levodopa-induced dyskinesia (LID), and `2–10 mg` BID in Rett syndrome (`NCT02790034`). Failed primary endpoints in both PD (`NCT00105508` responder `37.2%` vs `39.5%` placebo at Wk 24; lowest SUCRA `0.012` across `12` agents in `PMID:40808408`) and Rett syndrome (`NCT02790034` terminated for lack of efficacy).
- **PK Gaps & Physicochemical Profile**: Quantitative human `Cmax`, oral `%F`, `t1/2`, `fu`, and CSF concentrations were absent from retrieved EuropePMC abstracts and ClinicalTrials.gov results (`MW 348.42`, `ALogP 4.37`, `PSA 34.15 Å²`, `HBD 1`, consistent with CNS permeation).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL220808`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 348.42`, `ALogP 4.37`, `PSA 34.15`, `0` Ro5 violations, `QED 0.74`.
- **Targets vs. ROCK2**: Flagged `known_primary_target` **5-HT1A receptor (`CHEMBL273` rat `Ki = 2.239 nM`, `pChEMBL = 8.65`; human `EC50 = 77.62 nM`)** and **D2 dopamine receptor (`CHEMBL339` rat `Ki = 19.05 nM`, `pChEMBL = 7.72`; silent D2 antagonist `PMID:17300168`)**, plus `5-HT2A` (`Ki = 2,138 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL (`4` records); docking `-9.899 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Clinical trials document significant CNS/dopaminergic toxicity:
  - In `NCT00105508` (`n=252/arm`), **depression more than doubled (`15/252` vs `7/252`)** alongside dyskinesia (`24/252` vs `19/252`), parkinsonism (`24/252`), and falls (`28/252` vs `21/252`).
  - In `NCT00105521`, **parkinsonism aggravated (`35/97` at `4 mg/d`, `32/102` at `10 mg/d` vs `27/98` placebo)** and dyskinesia aggravated (`11/101`, `10/102` vs `7/98`).
  - In `NCT02790034` (`5–10 mg BID`, `n=56`), SAEs reached **`10/56` (`17.9%`) vs `5/39` (`12.8%`) placebo** (QT prolongation, neutropenia, acute respiratory failure), with seizures in `15/56` (`26.8%`) vs `5/39` (`12.8%`) and somnolence in `10/56`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` total trials (`NCT00105508`, `NCT00105521`, `NCT00314288`, `NCT02790034`, `NCT00310661`), `1` in aging search (`NCT02790034`); zero `ROCK2` studies.
- **Conclusion**: Potent `2.2 nM` 5-HT1A / `19 nM` D2 antagonism driving parkinsonism worsening, depression, seizures, and QT/neutropenia SAEs enforces `PK_SAFETY_BLOCK`.
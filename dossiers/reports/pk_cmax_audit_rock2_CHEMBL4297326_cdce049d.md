<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297326 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SLX-4090 (`KD026`) -> ROCK2 (`rock2_CHEMBL4297326`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Gut-Restricted PK, and Negligible Systemic Exposure
- **Clinical Development & Regimen**: Oral **enterocyte-selective microsomal triglyceride transfer protein (`MTP`, `CHEMBL2364681`) inhibitor** (`KD-026` / `KD026`, `CHEMBL4297326`, `max_phase=2.0`; OpenFDA returned not found). Evaluated in `5` Phase II metabolic trials (`NCT00562575` hypertriglyceridemia `n=24`; `NCT00810979` +statin hyperlipidemia `n=133`; `NCT00871936` `n=82` and `NCT02434744` `n=121` +metformin T2D; `NCT01675154` T1HLP `n=5`, terminated due to drug unavailability; dosed at `200 mg` `4×50 mg` TID with meals in `NCT01675154`).
- **Intentional Zero Systemic Exposure (`PMID:21406547`)**: Designed specifically to inhibit jejunal enterocytic MTP (`IC50 ≈ 8 nM`; Caco-2 ApoB `IC50 ≈ 9.6 nM`) **without entering systemic circulation**:
  - **Oral dosing in fasted rodents left SLx-4090 undetectable (`<5 ng/mL` LLOQ = `<9.1 nM` at MW `546.55`) in BOTH systemic serum and portal vein serum** after single or multiple oral doses (`PMID:21406547`), and did not inhibit hepatic triglyceride secretion.
  - Quantitative human plasma `Cmax`, `%F`, `fu`, `t1/2`, and CSF PK were not published in EuropePMC or the `5` ClinicalTrials.gov records (`NCT00871936`/`NCT00810979` measured plasma SLx-4090 as secondary endpoints without posted results).
- **Physicochemical Liabilities**: Violates two Lipinski rules—**`MW 546.55`**, **`ALogP = 7.19`**, `PSA = 67.87 Å²`, `HBD = 1`, **`2` Ro5 violations**, **`QED = 0.29`**—precluding BBB or systemic target engagement.

## 2. ChEMBL Properties and Safety Profile
- **ChEMBL (`CHEMBL4297326`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` bioactivity records (`0` ROCK2 potency; docking `-9.842 kcal/mol`, `md_verdict: null`).
- **Safety**: Unlike systemic hepatic MTP inhibitors, `SLx-4090` caused **no liver enzyme elevation, hepatic steatosis, or toxicity** in rats up to `1,000 mg/kg/day` for `90` days (`PMID:21406547`). Clinical GI AEs (`NCT01675154`) included diarrhea, abdominal pain, and stool urgency (`1` pancreatitis event on Orlistat+SLx-4090).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` Phase II trials (`0` aging trials).
- **Conclusion**: Engineered gut-restricted pharmacology with undetectable (`<5 ng/mL`) systemic/portal exposure, `ALogP 7.19` (`QED 0.29`), and zero `ROCK2` potency definitively establishes `PK_LOW_EXPOSURE`.
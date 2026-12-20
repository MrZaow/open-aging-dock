<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095105 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lorundrostat -> ROCK2 (`rock2_CHEMBL5095105`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Development & Regimen**: Investigational Phase 3 oral aldosterone synthase inhibitor (`MT-4129` / `MLS-101`, `CHEMBL5095105`, `max_phase=3.0`, OpenFDA not found). Dosed at **`50 mg` to `100 mg` PO QD** in uncontrolled/resistant hypertension (`NCT06153693`, `n=1,083`; `NCT05968430` 52-wk OLE, `n=1,076`; `NCT05001945`, `12.5–100 mg QD` / `12.5–25 mg BID`) and `25 mg QD` in CKD (`NCT06150924`).
- **Human Plasma PK (`PMID:39152532` / `PMC11329366` Table 3)**:
  - **Single Ascending Doses (`5–800 mg`)**: Rapid absorption (`median Tmax = 1.0–1.5 h`), **`t1/2 = 7.9–10.5 h`**, `CL/F = 18.7–27.6 L/h`. At **`50 mg`**: `Cmax = 572.8 ± 205.7 ng/mL` (**`1.27 µM`** at MW `451.58`), `AUC0-∞ = 2,157 ng·h/mL`, `t1/2 = 9.1 h`. At **`100 mg`**: `Cmax = 1,211.0 ± 248.3 ng/mL` (**`2.68 µM`**), `AUC0-∞ = 5,376 ng·h/mL`, `t1/2 = 10.0 h`.
  - **Multiple Ascending Doses (`40–360 mg QD ×7d`)**: Minimal accumulation (`1.15–1.19×`), urinary unchanged `1.2%–2.6%` (`CL_R = 0.3–0.6 L/h`). Day 7 **`Cmax = 365.1 ng/mL` (`808 nM`)** at `40 mg`, **`1,038.7 ng/mL` (`2.30 µM`)** at `120 mg` (`t1/2 = 11.9 h`), and **`3,812.1 ng/mL` (`8.44 µM`)** at `360 mg`.
- **%F, Protein Binding & BBB**: Absolute `%F`, clinical `fu`, and human CSF/BBB PK were not reported (`ALogP 1.53`, `PSA 103.35 Å²` disfavors passive BBB permeation).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5095105`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 451.58`, `ALogP 1.53`, `PSA 103.35`, `0` Ro5 violations, `QED 0.69`.
- **Targets vs. ROCK2**: Flagged `known_primary_target` **Cytochrome P450 11B2 (`CHEMBL2722`, `IC50 = 9.0 nM`, `pChEMBL = 8.05`)** (`374-fold` selective over `CYP11B1`). Zero experimental `ROCK2` bioactivity in ChEMBL (`1` record); docking `-9.893 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Clinical exposure (`1.27–2.68 µM` total) saturates `CYP11B2` (`9.0 nM`) by `>100-fold`. Meta-analyses (`N = 1,568`, `PMID:42724901`, `PMID:41251750`, `PMID:43017662`, `PMID:42260805`) show significantly elevated **hyperkalemia (`RR = 5.47–8.16`)**, **symptomatic hypotension (`RR = 3.10`)**, **hyponatremia (`RR = 1.95`)**, and **eGFR decline** (`9/58` hyperkalemia and `6/58` eGFR drop vs `2/57` placebo in `NCT06150924`, including hyperkalemia and AKI SAEs; `9/30` hyperkalemia at `25 mg BID` in `NCT05001945`), plus `1` sinus tachycardia (`117 bpm`) withdrawal at `360 mg` (`PMC11329366`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` lorundrostat/`MT-4129` trials (`NCT06153693`, `NCT05968430`, `NCT05769608`, `NCT06150924`, `NCT02953132`, `NCT06785454`; note `MLS101` also collided with unrelated psilocybin trials), all including `OLDER_ADULT` hypertension/CKD; zero `ROCK2` endpoints.
- **Conclusion**: Potent `9.0 nM` CYP11B2 aldosterone suppression causing hyperkalemia, hypotension, hyponatremia, and eGFR decline precludes normotensive chronic `ROCK2` repurposing (`PK_SAFETY_BLOCK`).
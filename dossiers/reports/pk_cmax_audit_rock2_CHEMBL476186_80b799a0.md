<!-- task_key=pk_cmax_audit:rock2_CHEMBL476186 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Eribaxaban -> ROCK2 (`rock2_CHEMBL476186`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Oral PK, and Quantitative Gaps
- **Clinical Regimens & Trials**: Discontinued/unapproved oral, selective, direct reversible **Factor Xa inhibitor** (`PD-0348292` / `PD 0348292`; OpenFDA exact search `not_found_or_404`—note synonym `"292"` was excluded to avoid false positives). Evaluated in three Phase 1 studies (`PMID:27119575`: SAD `0.1–150 mg`, MAD `5–30 mg q12h` in young, `5 mg` single in elderly) and a `1,225`-patient Phase 2 total knee replacement thromboprophylaxis trial (`NCT00306254`, `PMID:23782955`: `0.1–10 mg` PO QD for `6–14` days vs enoxaparin `30 mg` BID).
- **Human PK (`PMID:27119575`)**: Oral exposure increased less than proportionally above `20 mg`; median **`Tmax = 3–4 h`** and mean terminal **`t1/2 ≈ 10 h`**, with concentration-dependent inhibition of thrombin generation and dose-related PT/INR elevation. Neutral at blood pH `7.4` (`PMID:26861270`). **Numerical human `Cmax`, `%F`, `fu`/protein binding, and CSF/BBB PK were not printed** in retrieved abstracts (`MW 484.92`, `ALogP 3.89`, `PSA 92.67 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL476186`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.57`.
- **On-Target Coagulation Potency vs. ROCK2**: Sub-nanomolar **Coagulation factor X (`CHEMBL244`) inhibitor (`IC50 = 0.32 nM`, `pChEMBL = 9.49`)** (`EC50 = 0.055 µg/mL` in rabbit `CHEMBL374`). Zero `ROCK2` bioactivity across `16` ChEMBL records (docking `-10.205 kcal/mol`).
- **Safety Blockers (Hemorrhagic Risk)**:
  - In `NCT00306254` (`PMID:23782955`), the dose equivalent to enoxaparin `30 mg BID` for VTE prevention was **`1.16 mg QD`**, and **total bleeding ranged from `4.9%` to `13.8%`** across doses (`vs 6.3%` for enoxaparin).
  - Multiple-dose Phase 1 cohorts (`5–30 mg q12h`, `PMID:27119575`) produced **minor bleeding-related adverse events** and dose-dependent anticoagulation (PT/INR elevation).

## 3. Audit Conclusion
- Chronic administration of a `0.32 nM` Factor Xa anticoagulant carrying `4.9%–13.8%` bleeding risk (with zero verified ROCK2 potency or published free `Cmax`) imposes a definitive `PK_SAFETY_BLOCK`.
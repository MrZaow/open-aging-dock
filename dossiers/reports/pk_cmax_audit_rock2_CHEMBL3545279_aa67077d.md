<!-- task_key=pk_cmax_audit:rock2_CHEMBL3545279 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Efatutazone Hydrochloride -> ROCK2 (`rock2_CHEMBL3545279`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Low Human Plasma Cmax
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 oral thiazolidinedione (TZD) **PPARγ agonist** (`CS-7017` / `RS5444` / `inolitazone`, `CHEMBL3545279`, `max_phase=2.0`, OpenFDA not found). Dosed at **`0.10–1.15 mg` PO BID** (`RP2D = 0.50 mg PO BID`, `PMID:22570147`; `0.15–0.50 mg BID`, `PMID:23589525`). Multiple Phase 1/2 trials were terminated (`NCT00986440` market change, `NCT00603941` low accrual, `NCT01504490` `"Drug no longer available"`).
- **Human Plasma Cmax (`PMID:23589525`)**: Exposure was approximately dose proportional (`PMID:22570147`), but because clinical potency restricts dosing to sub-milligram levels, median peak serum `Cmax` reached only **`8.6 ng/mL` (`17.1 nM` at MW `502.60`)** at `0.15 mg BID` and **`22.0 ng/mL` (`43.8 nM`)** at `0.30 mg BID`.
- **PK Gaps & Physicochemical Liabilities**: Quantitative human `%F`, `t1/2`, `fu`, and CSF/BBB PK were not published (`MW 502.60`, `ALogP 5.04`, `PSA 108.47 Å²`, **`2` Ro5 violations**, `QED 0.34`).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL3545279`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 502.60`, `ALogP 5.04`, `PSA 108.47`, `2` Ro5 violations, `QED 0.34`.
- **Targets vs. ROCK2**: Annotated **PPARγ (`CHEMBL235`) agonist**. Zero experimental `ROCK2` bioactivity in ChEMBL (`0` pChEMBL records); docking `-10.583 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Severe TZD fluid-retention and hematologic toxicity even at `0.10–0.50 mg BID`:
  - **`PMID:22570147` (`n=31`)**: **Peripheral edema in `53.3%`** (often requiring diuretics) and **3 fluid-retention DLTs** (`0.10`, `0.25`, `1.15 mg` cohorts).
  - **`NCT00986440` (`0.5 mg`, `n=41` vs `42` placebo)**: **Anemia in `15/41` (`36.6%`) vs `0/42` placebo** (SAE anemia `3/41`), asthenia `10/41` vs `2/42`, facial/generalized edema, and tachycardia (`3/41`).
  - **`NCT02249949` (`n=11`)**: **Limb edema `8/11` (`72.7%`), anemia `6/11` (`54.5%`), Grade ≥3 AEs `6/11` (`54.5%`), Grade ≥4 AEs `3/11` (`27.3%`)**, small intestinal perforation SAE (`1/11`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` oncology trials (`NCT00986440`, `NCT02249949`, `NCT00967616`, `NCT00806286`, `NCT02152137`), `0` in aging searches; zero `ROCK2` endpoints.
- **Conclusion**: Low `17–44 nM` total `Cmax` (`2` Ro5 violations), `53–73%` edema with fluid-retention DLTs, and `37–55%` anemia mandate `PK_SAFETY_BLOCK`.
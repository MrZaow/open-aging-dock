<!-- task_key=pk_cmax_audit:rock2_BROAD_04396 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tivantinib -> ROCK2 (`rock2_BROAD_04396`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK
- **Clinical Development & Regimen**: Unapproved, failed Phase 3 oral oncology agent (`ARQ 197`, `CHEMBL2103882`, `max_phase=3.0`, OpenFDA not found). Dosed at `120 mg`, `240 mg`, or `360 mg` orally twice daily (`PMID:34804015`, `PMID:34180036`, `PMID:34164713`). Failed primary endpoints in two large Phase 3 HCC trials: **METIV-HCC** (`NCT01755767`) and **JET-HCC** (`120 mg BID`, `n=195`, `PMID:32716114`, `PFS HR 0.74, P = 0.082`; `OS HR 0.82`).
- **PK & DDI Profile**: In a `28`-patient cocktail DDI study (`360 mg BID`, `PMID:28865153`), tivantinib had minimal effect on CYP1A2/2C9/2C19/3A4 probes (`AUC ratios 0.83–0.97`) but **reduced P-gp substrate digoxin `AUC` (`0.69`) and `Cmax` (`0.75`)**. Greater tivantinib exposure correlated with greater hematologic toxicity (`PMID:30128950`). Quantitative human `Cmax`, `%F`, `fu`, and CSF/BBB PK were absent from retrieved EuropePMC abstracts (`MW 369.42`, `ALogP 3.59`, `PSA 66.89 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2103882`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 369.42`, `ALogP 3.59`, `PSA 66.89`, `0` Ro5 violations, `QED 0.53`.
- **Potency vs. ROCK2**: Annotated as a non-ATP-competitive **c-MET inhibitor** (`Ki = 335 nM`, `IC50 = 360 nM`, `Kd = 511 nM`), but binds **mitochondrial dynamin-like GTPase `OPA1` (`Kd = 17.0 nM`, `pChEMBL = 7.77`)**, `HMOX2` (`Kd = 119 nM`), and `eIF5B` (`Kd = 232 nM`), and clinically acts as a **cytotoxic tubulin/mitotic-spindle disruptor** (`PMID:34164713` reduced skin tubulin in `4/11` patients; `PMID:41729336` prolonged mitotic block). Zero `ROCK2` bioactivity in ChEMBL (`306` records); docking `-10.893 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Severe dose-limiting hematologic cytotoxicity—in Phase 3 JET-HCC (`120 mg BID`, `PMID:32716114`), **Grade ≥3 neutropenia (`31.6%`), leukocytopenia (`24.8%`), and anemia (`12.0%`)** occurred; RCT meta-analysis (`PMID:37083791`) confirms **`OR = 11.76` (Grade ≥3 neutropenia, `P = 0.0008`)** and **`OR = 14.0` (Grade ≥3 leukopenia, `P = 0.01`)**. Combination studies also reported Grade 3 hypertension DLTs (`PMID:34164713`) and intolerable neutropenia/thrombocytopenia (`PMID:30128950`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `46` total oncology trials (`NCT01755767`, `NCT01656265`, `NCT01178411`, `NCT00612703`), `1` in aging search (`NCT01468922`); zero ROCK2 endpoints.
- **Conclusion**: Cytotoxic tubulin/mitotic disruption and `17 nM` OPA1 binding driving `31.6%` Grade ≥3 neutropenia (`OR 11.76`) and `24.8%` leukopenia enforce `PK_SAFETY_BLOCK`.
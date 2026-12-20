<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095079 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Povorcitinib (`INCB054707`) -> ROCK2 (`rock2_CHEMBL5095079`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Clinical Status, and Human Plasma PK
- **Clinical Development & Regimen**: Investigational oral selective JAK1 inhibitor (`CHEMBL5095079`, `max_phase=3.0`; OpenFDA returned not found). Evaluated at **`45 mg` and `75 mg` orally once daily** in Phase III hidradenitis suppurativa (**STOP-HS1/STOP-HS2**, `NCT05620823`, `NCT05620836`, `n=1,227`, `PMID:42493571`/`PMC13473019`) and `15–75 mg QD` in Phase II vitiligo (`NCT04818346`, `n=171`, `PMID:40518122`).
- **Human Plasma Cmax & Half-Life (`PMC13696601`)**: At the clinical **`75 mg QD`** dose, **`Cmax = 1,620 nM` (`1.62 µM`, `~822 ng/mL` at MW `507.47`)**, with a long mean elimination **`t1/2 = 35–40 h`** in healthy volunteers (`PMID:42825998`/`PMC13696601`).
- **%F, Protein Binding, and BBB Gaps**: Quantitative human oral `%F`, plasma `fu`, and human CSF/BBB PK were not reported in retrieved EuropePMC texts (`MW 507.47`, `ALogP 3.98`, `PSA 102.63 Å²`, `HBD 2`, `1` Ro5 violation). Skin biopsy LC-MS/MS bioanalysis is validated (`NCT06505265`, `PMID:41504465`), confirming peripheral dermatologic distribution.

## 2. ChEMBL Properties, Kinome Selectivity vs. ROCK2, and Safety Blockers
- **ChEMBL (`CHEMBL5095079`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 507.47`, `ALogP 3.98`, `PSA 102.63`, `1` Ro5 violation, `QED 0.49`.
- **Direct Evidence Against ROCK2 Potency (`PMC13696601`)**: In full **370-kinase panel profiling at `100 nM` (`10 µM` ATP)**, **povorcitinib did NOT achieve ≥50% inhibition of `ROCK2`** (whereas comparator baricitinib hit `ROCK2` at `IC50 = 315 nM`), and ChEMBL contains `0` `ROCK2` bioactivity records (docking `-10.554 kcal/mol`). Conversely, it potently inhibits **JAK1** (`CHEMBL2835`, `IC50 = 6.2 nM` at `100 µM` ATP; `16–40 nM` at `1 mM` ATP; `75 nM` in ChEMBL), **PI3Kδ** (`CHEMBL3130`, `IC50 = 10.0 nM` flagged in `known_primary_target`, `250 nM` in ChEMBL), **CK1γ1** (`192 nM`), **TYK2** (`141–692 nM`), **TYRO3/AXL** (`300 nM`), and **JAK2** (`360–2,000 nM`).
- **Safety Blockers (`PMC13473019`, `PMC13774900`, `NCT04818346`)**: Chronic `1,620 nM` peak exposure with `35–40 h` `t1/2` drives sustained systemic JAK1/PI3Kδ immunosuppression: through Week 54 in STOP-HS1/2 (`n=1,188` safety), serious TEAEs occurred in `5%` (`45 mg`) and `6%` (`75 mg`), TEAE discontinuations in `8%`, acne in `17–20%`, **herpes zoster in `23` patients** (`11` at `45 mg`, `12` at `75 mg`), plus `1` pulmonary embolism/DVT (`PMC13774900`), elevated CPK/AST/ALT (`NCT04818346`), and `4` cases of thrombocytopenia at `90 mg` in early Phase II (`PMC13774900`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `25` trials for `POVORCITINIB` (`22` for `INCB054707`); `0` aging/geroprotection trials.
- **Conclusion**: `1,620 nM` Cmax (`t1/2 35–40 h`) saturates JAK1/PI3Kδ immunosuppression (`<50%` ROCK2 inhibition at `100 nM`), causing zoster, VTE, and cytopenia risks (`PK_SAFETY_BLOCK`).
<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314521 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Imdatifan -> ROCK2 (`rock2_CHEMBL5314521`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Human PK, and BBB Penetration
- **Clinical Development & Dosing**: Discontinued investigational oral HIF-2α inhibitor (`NKT2152`, `CHEMBL5314521`, `max_phase=2.0`, OpenFDA not found). Both Phase 1/2 trials (`NCT05119335` ccRCC monotherapy `n=120`; `NCT05935748` combination `n=18`) were **terminated** due to sponsor portfolio reprioritization. Evaluated in `NCT05119335` across `8` continuous and loading/maintenance oral schedules (`PMID:43104112`).
- **Human PK (`PMID:42445002`, `PMID:43104112`)**: Exhibits very low human clearance and an **ultra-prolonged human elimination half-life (`t1/2 ≈ 38 days`)**, necessitating loading/maintenance dosing and producing sustained erythropoietin (EPO) suppression. Numerical human `Cmax`, absolute `%F`, `fu`/PPB, and quantitative human CSF levels were not published in retrieved abstracts.
- **BBB Penetration**: `PMID:42445002` reports high preclinical brain penetration (`MW 385.26`, `ALogP 4.83`, `PSA 53.25 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.75`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5314521`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 385.26`, `ALogP 4.83`, `PSA 53.25`, `QED 0.75`.
- **Targets vs. ROCK2**: Potent allosteric **HIF-2α/HIF-1β heterodimerization inhibitor** (`VEGFA` downstream suppression **`EC50 = 6.0 nM`**, `pChEMBL = 8.22` in ChEMBL). Zero `ROCK2` bioactivity across `6` ChEMBL records; docking `-9.878 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: In the first-in-human `NCT05119335` trial (`PMID:43104112`), **anemia, fatigue, and hypoxia** (on-target consequences of sustained EPO/HIF-2α blockade, `PMID:40620865`) were the most common adverse events. Combined with a **`~38-day` human half-life** that prevents rapid drug washout if hypoxia or anemia escalates in elderly patients, chronic repurposing is unsafe.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` trials (`NCT05119335` terminated, `NCT05935748` terminated, `NCT04524871` Morpheus-Liver); `0` aging trials.
- **Conclusion**: Mechanism-driven clinical anemia and hypoxia sustained over an unmanageable `38-day` human half-life, discontinued development, and unreported `Cmax`/`%F`/`fu` mandate `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:maob_BROAD_04601 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Veliflapon -> MAO-B (`maob_BROAD_04601`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Regimen**: Investigational oral FLAP inhibitor (`DG-031`, `BAY-X-1005`), **never FDA-approved** (`OpenFDA 404`; `"not brought to market"`, PMID:19876784). Short-term clinical studies dosed **`250 mg BID`** (`500 mg/day` for 7 days in healthy volunteers, PMID:8844447) and **`250–750 mg/day` for 4 weeks** in post-MI patients (PMID:15886380), reducing LTB4 by `26%` and MPO by `12%` at `750 mg/day` with good short-term tolerability. However, its pivotal Phase 3 ACS trial (**`NCT00353067`**) is **`SUSPENDED`** on ClinicalTrials.gov.
- **PK Gaps (%F, Cmax, Protein Binding, BBB)**: **Absolute human `%F`, `Cmax`, `t1/2`, plasma protein binding `%`, and BBB/CSF penetration were absent** from OpenFDA (`404`) and retrieved EuropePMC abstracts (`PMID:8844447` reported only Day 7 theophylline DDI geometric mean ratios `Cmax 94%`, `AUC_tau 101%` without absolute concentrations). Carboxylic acid lipophilicity (`ALogP 5.17`, `PSA 59.42 Å²`, `MW 361.44`) typically drives high albumin binding (`fu < 0.05`), and `3 µM` was required in vitro to disrupt 5-LO/FLAP nuclear assembly (PMID:26396238).

## 2. ChEMBL Properties, Potency, and Target Profile
- **ChEMBL (`CHEMBL88712`)**: Phase `3`, `oral=false` (metadata omission; oral tablets used clinically), `black_box_warning=0`, `withdrawn_flag=false`, `MW 361.44`, `ALogP 5.17`, `PSA 59.42`, `1` Ro5 violation, `QED 0.66`.
- **Targets vs. MAO-B**: Annotated **5-lipoxygenase activating protein (`FLAP`, `CHEMBL4550`)** inhibitor with ChEMBL potency on **`5-LO` (`IC50 = 60.0 nM` human, `26.0 nM` rat)** and off-target **`HDAC6` (`IC50 = 655.8 nM` human)**. **Zero experimental `MAO-B` bioactivity** in ChEMBL (`22` records; `6` at `pChEMBL >= 5`); docking `-11.863 kcal/mol` (`STABLE_BINDER`, RMSD `0.839 Å`). Note FLAP antagonism also suppresses pro-resolving lipoxins (PMID:37680719).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only `1` registered trial (`NCT00353067`, **`SUSPENDED`**, Acute Coronary Syndrome), **`0` aging trials**, zero `MAO-B` trials.
- **Conclusion**: Suspended Phase 3 development (`NCT00353067`), unapproved status (`OpenFDA 404`), absence of verified human `Cmax`/`%F`/`fu%` or chronic >4-week safety, and `60 nM` 5-LO / `656 nM` HDAC6 engagement enforce `PK_LOW_EXPOSURE`.
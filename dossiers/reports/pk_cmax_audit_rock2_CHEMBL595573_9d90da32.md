<!-- task_key=pk_cmax_audit:rock2_CHEMBL595573 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MK-0557 -> ROCK2 (`rock2_CHEMBL595573`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, PK Gaps, and CNS Status
- **Clinical Dosing Regimen (`CTGov` / `EuropePMC`)**: Oral tablets tested in `5` registered trials (`NCT00092859` Phase 3 `n=1,500` 2-year obesity; `NCT00092872` Phase 3 `n=359`; `NCT00533481` `n=497`; `NCT00533598`; `NCT00482430` `n=50`): **`1 mg/day` orally** for `24–52` weeks in obesity (`PMID:17712121`, `PMID:17426325`) and **`10 mg QD` orally** for `15` weeks in schizophrenia cognitive impairment (`NCT00482430`). **OpenFDA returned 404** (unapproved/discontinued).
- **Plasma Exposure, %F, and Protein Binding**: **Zero quantitative human plasma `Cmax`, `%F`, `fu`/`PPB`, or `t1/2` data** were available across retrieved EuropePMC abstracts or ClinicalTrials.gov records (`hasResults=False` for all `5` NCTs). Given the very low `1 mg/day` chronic clinical dose (and `10 mg/day` maximum CNS dose) selected for nanomolar GPCR occupancy, systemic unbound exposure is expected to be far below micromolar kinase/ROCK2 thresholds.
- **BBB Penetration**: Evaluated centrally in schizophrenia cognition (`NCT00482430`) and hypothalamic NPY5R obesity circuits (`PMID:17426325`), consistent with CNS-permeant physicochemical properties (`MW 406.42`, `ALogP 3.60`, `PSA 86.11 Å²`, `HBD 1`, `0` Ro5 violations), though quantitative human CSF/brain `Kp,uu` was not retrieved.

## 2. ChEMBL Properties, Primary Target, and Safety
- **ChEMBL (`CHEMBL595573`)**: `max_phase = 3.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.67`. Annotated as a selective **Neuropeptide Y receptor type 5 (`CHEMBL4561`) antagonist (`IC50 = 1.259 nM`, `Ki = 1.6 nM`, `pChEMBL = 8.90`)**, with weak `D3` binding (`CHEMBL234 Ki = 3,566 nM`). Zero `ROCK2` bioactivity (`5` total records) and zero `hERG` data; docking `-10.448 kcal/mol` (`md_verdict: null`).
- **Tolerability & Efficacy Outcome**: Well tolerated over `24–52` weeks (`PMID:17712121` reported no serious drug-related adverse events and `76–79%` completion in combination arms), but failed to deliver clinically meaningful weight loss (`-1.6 kg` vs placebo over 52 weeks in `PMID:17426325`; no additive effect with sibutramine or orlistat in `PMID:17712121`), halting development.

## 3. Audit Conclusion
- Low oral clinical dosing (`1–10 mg/day`) paired with complete absence of verifiable human `Cmax`, `%F`, or `fu` data and `1.26 nM` NPY5R off-target potency yields `PK_LOW_EXPOSURE`.
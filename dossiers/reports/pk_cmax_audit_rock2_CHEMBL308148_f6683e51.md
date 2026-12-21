<!-- task_key=pk_cmax_audit:rock2_CHEMBL308148 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Saredutant -> ROCK2 (`rock2_CHEMBL308148`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: Investigated orally at `30 mg` and `100 mg` once daily for `8–52 weeks` across `13` completed Phase 3 trials in Major Depressive Disorder (MDD) and Generalized Anxiety Disorder (GAD), including elderly MDD (`NCT00415142`, `100 mg` QD, `n=393`) and 52-week adult/elderly safety (`NCT00250653`, `n=365`).
- **PK Parameters & BBB**: Quantitative human `%F`, plasma `Cmax`, `t1/2`, and protein binding `%` were not reported in retrieved EuropePMC abstracts or ClinicalTrials.gov records (none of the 13 trials posted results; OpenFDA `404`). Preclinical behavioral CNS activity (`5–20 mg/kg` i.p./s.c. in rodents, `PMID:22695046`, `PMID:18045668`) indicates central NK2 engagement (`PSA 52.65 Å²`, `HBD 1`), though high `MW` (`552.55`) and extreme lipophilicity (`ALogP 6.37`, `2` Ro5 violations) favor low solubility and extensive plasma protein binding (`fu << 1%`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL308148`)**: `max_phase=3.0`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 552.55`, `ALogP 6.37`, `PSA 52.65`, `2` Ro5 violations, `QED 0.34`.
- **On-Target vs. ROCK2**: Picomolar/sub-nanomolar **Neurokinin 2 (`NK2`, `CHEMBL2327`)** antagonist (`IC50 = 0.13–0.44 nM`, `Ki = 0.5 nM`; rabbit `Kd = 0.033–0.050 nM`; `NK1` `Ki = 0.51 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL (`14` records); docking `-9.982 kcal/mol`.
- **Safety & Development Status**: No ChEMBL drug warnings; however, Sanofi discontinued Phase 3 antidepressant development after failing to establish efficacy (`PMID:22776916`, `PMID:39085220`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `13` completed Phase 3 trials (`NCT00390533`, `NCT00417118`, `NCT00415142`, `NCT00250653`, `NCT00629551`, `NCT00531622`), `2` flagged in elderly/aging queries (`NCT00415142`, `NCT00250653`), all psychiatric.
- **Conclusion**: Absent human `Cmax`/`%F`/`fu` quantification, 2 Ro5 violations (`MW 552.55`, `ALogP 6.37`) predicting minimal unbound exposure, and `0.13–0.51 nM` NK2/NK1 saturation without ROCK2 potency support `PK_LOW_EXPOSURE`.
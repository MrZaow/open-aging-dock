<!-- task_key=pk_cmax_audit:rock2_CHEMBL218166 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Bifeprunox -> ROCK2 (`rock2_CHEMBL218166`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human PK Gaps
- **Clinical Dosing & Status**: Investigational oral atypical antipsychotic (`DU-127090`, `CHEMBL218166`, `max_phase=3.0`, OpenFDA label not found, `18` FAERS reports). Evaluated in schizophrenia at **`20 mg/day` maintenance** (titrated from `0.25 mg` up to `20–30 mg/day` over 20–28 days to mitigate nausea/vomiting; `NCT00658645`, `NCT00366704`, `NCT00347425`).
- **PK Parameters (`%F`, `Cmax`, `PPB`, `t1/2`)**: Quantitative human `%F`, plasma `Cmax` (total and unbound), plasma protein binding, and `t1/2` are **not published** in retrieved EuropePMC abstracts or ClinicalTrials.gov records.
- **BBB Penetration**: Physicochemically favorable for passive CNS entry (`MW 385.47`, `ALogP 4.11`, `PSA 52.48 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.57`), consistent with central `D2`/`5-HT1A` clinical pharmacodynamics.

## 2. ChEMBL Potency, Off-Target Profile, and Safety Blockers
- **ChEMBL (`CHEMBL218166`)**: Picomolar **D2 dopamine receptor (`CHEMBL217`)** partial agonist (**`Ki = 0.04 nM`**, `pChEMBL = 10.40`; `IC50 = 2.9 nM`) and **5-HT1A (`CHEMBL214`)** partial agonist (`Ki = 9.3 nM`, `pChEMBL = 8.03`; `5-HT2A Ki = 3,311.31 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.704 kcal/mol` (`md_verdict: null`).
- **Safety & Regulatory Blockers**: Development was **terminated in 2009 after FDA NDA rejection** due to insufficient efficacy beyond approved antipsychotics and **concern over a patient death while on the drug** (`PMID:27732740`). Multiple Phase 3 trials were terminated for inadequate efficacy (`NCT00658645`, `NCT00704509`), and patient-level AE burden worsened dose-dependently (`PMID:29081922`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `20` total trials (`1` in aging-filtered search; `NCT00347425`, `NCT00366171`, `NCT00139906`, `NCT00230828`), all psychiatric/schizophrenia; zero ROCK2 or aging endpoints.
- **Conclusion**: FDA NDA rejection with an on-drug death concern, `0.04 nM` D2 partial agonism, unpublished human `Cmax`/`%F`/`fu`, and zero ROCK2 potency enforce `PK_SAFETY_BLOCK`.
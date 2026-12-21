<!-- task_key=pk_cmax_audit:rock2_CHEMBL3113734 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: UK-500001 -> ROCK2 (`rock2_CHEMBL3113734`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Inhaled Route, and Human PK Gaps
- **Clinical Regimen & Status**: Discontinued **inhaled dry-powder PDE4 inhibitor** (`UK-500,001`, `CHEMBL3113734`, `max_phase=2.0`, `oral=false`, `parenteral=false`, OpenFDA label not found, `0` ClinicalTrials.gov trials). Tested in a Phase 2, 6-week double-blind COPD trial (`N=209`) at **`0.1 mg`, `0.4 mg`, and `1.0 mg` inhaled BID** (`PMID:19213793`).
- **Human PK Gaps**: Specifically designed for topical pulmonary delivery to minimize systemic exposure (`PMID:32226383`, `PMID:25576075`); **quantitative human plasma `Cmax`, `%F`, `PPB`/`fu`, `t1/2`, and CSF data are unpublished** in retrieved EuropePMC abstracts.
- **Physicochemical Profile**: `MW 499.49` (borderline Ro5), `ALogP 4.78`, `PSA 100.55 Å²`, `HBD 3`, `0` Ro5 violations (`QED 0.45`); high PSA and inhalation-only dosing disfavor systemic or CNS exposure.

## 2. ChEMBL Potency and Clinical Trial Outcome
- **Targets vs. ROCK2**: Sub-nanomolar pan-PDE4 inhibitor across **PDE4B (`CHEMBL275`)**, **PDE4D (`CHEMBL288`)**, and **PDE4A (`CHEMBL254`) (`IC50 = 0.38 nM`, `pChEMBL = 9.42`)**, with human PBMC `IC50 = 3.981 nM` and rat blood `IC50 = 39.81 nM`. Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.562 kcal/mol`.
- **Efficacy & Safety (`PMID:19213793`)**: The Phase 2 COPD trial was **stopped at planned interim analysis for futility** (no effect on trough `FEV1` or symptom scores at 6 weeks). Although generally tolerated, **PDE4-class systemic adverse effects were observed at the `1.0 mg BID` dose**, highlighting a narrow therapeutic ratio (`0.38 nM` PDE4A/B/D potency vs unachieved systemic exposure).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` trials registered on ClinicalTrials.gov (`0` aging trials).
- **Conclusion**: Inhaled-only `0.1–1.0 mg BID` lung-restricted dosing with unpublished systemic `Cmax`/`%F`/`fu`, Phase 2 futility, and `0.38 nM` PDE4 off-target liability establishes `PK_LOW_EXPOSURE`.
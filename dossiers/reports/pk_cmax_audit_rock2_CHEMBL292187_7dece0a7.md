<!-- task_key=pk_cmax_audit:rock2_CHEMBL292187 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Elopiprazole -> ROCK2 (`rock2_CHEMBL292187`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Clinical Status, and Human PK Gaps
- **Clinical Status & Regimen**: Unapproved, stalled investigational phenylpiperazine antipsychotic (`DU-29894`, `CHEMBL292187`, `max_phase=2.0`, `oral=false` flag in ChEMBL, OpenFDA label not found, **`0` ClinicalTrials.gov records**). Evaluated in a 1995 double-blind, six-way crossover volunteer study (`n=19` healthy men, `PMID:7756102`) at **single oral doses of `3 mg` and `10 mg`**.
- **Human PK & BBB Profile**: Although plasma sampling was performed at `2, 3, 4, and 24 h` post-dose (`PMID:7756102`), **quantitative human `Cmax`, `%F`, `PPB`/`fu`, and `t1/2` are unpublished** in retrieved EuropePMC abstracts. Lipophilic, low-PSA scaffold (`MW 375.45`, `ALogP 4.89`, `PSA 35.41 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.55`) confirms rapid BBB penetration via direct human CNS neuroendocrine effects.

## 2. ChEMBL Potency and Neuroendocrine Safety Blockers
- **Targets vs. ROCK2**: Sub-nanomolar human **D2 dopamine receptor (`CHEMBL217`, `Ki = 0.42 nM`, `pChEMBL = 9.38`)** and **5-HT1A (`CHEMBL214`, `Ki = 1.5 nM`, `pChEMBL = 8.82`)** ligand, plus rat `5-HT2` (`Ki = 120 nM`), `α1-adrenergic` (`Ki = 220 nM`), and SARS-CoV-2 (`EC50 = 1,100 nM`, `PMID:33762960`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.273 kcal/mol`.
- **Human Pharmacodynamic Liabilities (`PMID:7756102`)**: At `3 mg` and `10 mg` PO, elopiprazole produced **statistically significant hyperprolactinemia** (`3 mg` comparable to `3 mg` haloperidol; `10 mg` significantly larger), and `10 mg` triggered **significant elevations in ACTH, cortisol, and growth hormone plus significant hypothermia** (`5-HT1A` agonism).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` trials on ClinicalTrials.gov; no active clinical development.
- **Conclusion**: Potent `0.42 nM` D2 / `1.5 nM` 5-HT1A CNS activity driving hyperprolactinemia, HPA/GH activation, and hypothermia—with unpublished human `Cmax`/`%F`/`fu` and zero ROCK2 potency—mandates `PK_SAFETY_BLOCK`.
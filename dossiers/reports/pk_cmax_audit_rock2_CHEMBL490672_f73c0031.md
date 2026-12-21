<!-- task_key=pk_cmax_audit:rock2_CHEMBL490672 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Filibuvir -> ROCK2 (`rock2_CHEMBL490672`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Investigational Phase 3 non-nucleoside HCV NS5B polymerase inhibitor (`PF-00868554`); unapproved (`OpenFDA` drug label returned `404`, `5` non-specific FAERS reports). Development stalled after Phase 2b `NCT00987337` (`N=288`, `PMID:24927607`) failed to improve SVR (`41.7%` / `39.6%` vs `45.8%` placebo) due to viral relapse (`35.9%–42.9%`) and M423 resistance (`PMID:22203605`).
- **Clinical Dosing Regimens**: Oral `100–700 mg` BID (`200–1,400 mg/day` for `3–10 days` in Phase 1b, `PMID:21488067`), `300–600 mg` BID for `24 weeks` (`NCT00987337`, `NCT00720434`, `PMID:24927607`), `100–300 mg` single dose (`NCT01051232`), `200 mg` hepatic impairment (`NCT00651027`), and `750 mg` oral tablet/solution bioavailability (`NCT00861458`).
- **PK Parameters (%F, Cmax, Unbound Fraction)**: Quantitative human `%F`, plasma `Cmax`, and human plasma protein binding `%` (`fu`) were **not reported** in any retrieved EuropePMC abstract or ClinicalTrials.gov record (`0` of `11` trials posted results). Preclinical studies (`PMID:19307358`, `PMID:21154154`) note good animal oral PK and retention of HCV replicon `EC50` (`59–75 nM`) in the presence of human serum proteins.
- **BBB / CNS Penetration**: Poorly positioned for passive CNS access (`MW 503.65`, `ALogP 5.12`, `PSA 102.50 Å²`, `2` Ro5 violations); zero human CSF or brain PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL490672`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 503.65`, `ALogP 5.12`, `PSA 102.50`, `HBD 1`, `2` Ro5 violations, `QED 0.43`.
- **Target Gap vs. ROCK2**: Potent allosteric **HCV NS5B RdRp** (`CHEMBL5375`) inhibitor (`IC50 = 7.0 nM`, `pChEMBL = 8.15`; HCV replicon `EC50 = 18.7–25.0 nM`). Zero experimental `ROCK2` or `ROCK1` bioactivity in ChEMBL (`27` total records); in silico docking `-10.223 kcal/mol`.
- **Safety**: Well tolerated in short-term Phase 1b (`0` SAEs/deaths, `PMID:21488067`) and `24-week` Phase 2b (`PMID:24927607`; nausea, fatigue, headache, insomnia similar to placebo); non-cytotoxic up to `320 µM` in human cell lines (`PMID:19307358`). `NCT00875628` was terminated prior to dosing due to FDA US IND instructions, explicitly with no safety concerns.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `11` total trials (`NCT00987337`, `NCT00861458`, `NCT00823745`, `NCT01051232`, `NCT00651027`, `NCT00445315`, `NCT00671671`, `NCT00720434`, `NCT00918476`, `NCT01210404`, `NCT00875628`), `0` aging trials.
- **Conclusion**: Absent quantitative human `Cmax`/`%F`/`fu` metrics, `2` Ro5 violations (`MW > 500`, `ALogP > 5`) with `PSA 102.50 Å²`, discontinued HCV development, and zero experimental `ROCK2` potency enforce `PK_LOW_EXPOSURE`.
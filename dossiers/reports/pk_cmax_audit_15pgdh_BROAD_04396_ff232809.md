<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04396 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tivantinib -> 15-PGDH (`15pgdh_BROAD_04396`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability, and Human Exposure
- **Clinical Dosing Regimen**: Investigational oral capsule/tablet dosed at `120–360 mg` twice daily (`360 mg BID` in Phase 1/DDI studies PMID:28865153, PMID:34164713, PMID:34180036; reduced to `120 mg BID` in Phase 3 `METIV-HCC` `NCT01755767` and `JET-HCC` PMID:32716114 due to `CYP2C19`-dependent myelosuppression, PMID:28004284). Not FDA-approved (`OpenFDA` 404).
- **PK Parameters & DDI**: Quantitative human `%F`, `Cmax`, and plasma protein binding `%` were not reported in retrieved EuropePMC abstracts or posted `NCT01755767`/`NCT01178411` ClinicalTrials.gov results. At `360 mg BID`, tivantinib had minimal effect on CYP1A2/2C9/2C19/3A4 probes while reducing digoxin `Cmax` `25%` and `AUC` `31%` (PMID:28865153).
- **BBB**: `MW 369.42`, `ALogP 3.59`, `PSA 66.89 Å²` (physicochemically BBB-permeable; active in medulloblastoma/neuroblastoma cells PMID:41729336, PMID:39458991), though human CSF PK is uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2103882`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 369.42`, `ALogP 3.59`, `PSA 66.89`, `0` Ro5 violations, `QED 0.53`.
- **Targets vs. 15-PGDH**: Annotated c-MET inhibitor (`Ki = 335 nM`, `IC50 = 360 nM`, `Kd = 511 nM`), but more potently binds mitochondrial **OPA1 (`Kd = 17.0 nM`, `pChEMBL = 7.77`)** and **HMOX2 (`Kd = 119 nM`)**, and functions clinically as an **antimitotic microtubule/tubulin inhibitor** (reduced skin tubulin in `4/11` patients, leading to early trial termination `NCT01749384`, PMID:34164713; prolonged mitotic arrest, PMID:41729336). Zero `15-PGDH` bioactivity in ChEMBL (`306` records) or EuropePMC.
- **Safety Blockers**: Failed both Phase 3 HCC trials (`NCT01755767` `n=383`: OS `8.4 vs 9.1 mo`; `NCT02029157` `n=195`: PFS `2.8 vs 2.3 mo`, `p=0.082`, PMID:32716114, PMID:34804015) with severe **grade ≥3 neutropenia (`31.6%`; meta-analysis `OR = 11.76`, `p = 0.0008`), leukopenia (`24.8%`; `OR = 14.0`, `p = 0.01`), and anemia (`12.0%`)** (PMID:32716114, PMID:37083791), plus grade 3 hypertension with bevacizumab (PMID:34164713).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `46` total trials (`0` in aging search), all oncology (`NCT01755767`, `NCT01395758`, `NCT01178411`).
- **Conclusion**: Antimitotic tubulin/OPA1 (`17 nM`) cytotoxicity, severe grade ≥3 neutropenia (`31.6%`), CYP2C19 PK liability, and Phase 3 failure enforce `PK_SAFETY_BLOCK`.
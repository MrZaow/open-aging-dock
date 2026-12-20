<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03665 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: R-1487 -> 15-PGDH (`15pgdh_BROAD_03665`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, PK Gaps, and BBB Profile
- **Development & Trials**: Discontinued Phase 1 oral p38α inhibitor discovered alongside pamapimod (`PMID:21375264`, 2011; `max_phase=1.0` in ChEMBL, OpenFDA not found, **`0` trials on ClinicalTrials.gov**). While pamapimod advanced to Phase 2 RA, R-1487 did not progress clinically.
- **Human PK Gaps**: **Zero human `Cmax`, `AUC`, oral `%F`, `t1/2`, `fu`/PPB, or human brain/CSF PK parameters** are published in EuropePMC (`PMID:21375264` describes optimization for preclinical oral PK only; `PMID:40284035` and `PMID:34410619` report mouse brown-adipose and inflammation PET/SPECT radiotracer biodistribution, not human PK).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1230122`)**: `max_phase=1.0`, `oral=false` (unflagged), `black_box_warning=0`, `withdrawn_flag=false`, `MW 388.37`, `ALogP 2.99`, `PSA 78.27 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.74`.
- **Off-Target Kinase Potency vs. 15-PGDH**: Picomolar/low-nanomolar **MAPK14 (`p38α`) inhibitor (`Kd = 0.2 nM`, `pChEMBL = 9.70`; `IC50 = 10.0 nM`)**, with potent activity against **MAPK10 (`JNK3`, `Kd = 3.0 nM`)**, **NLK (`6.0 nM`)**, **MAPK9 (`JNK2`, `Kd = 9.0 nM`, `Ki = 25.1 nM`)**, **MAPK11 (`p38β`, `29 nM`)**, and **MAPK8 (`JNK1`, `29 nM`)**. Zero `hERG` data, zero FDA warnings, and zero experimental `15-PGDH` bioactivity across `30` ChEMBL records (`STABLE_BINDER` docking `-10.677 kcal/mol`, `RMSD 1.062 Å`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`ct_all=0`, `ct_aging=0`).
- **Conclusion**: Discontinued Phase 1 asset with `0` CT.gov trials, zero published human plasma/CSF PK (`Cmax`, `%F`, `t1/2`, `fu`), and `0.2 nM` p38α / `3–9 nM` JNK2/3 off-target liability -> `PK_LOW_EXPOSURE`.
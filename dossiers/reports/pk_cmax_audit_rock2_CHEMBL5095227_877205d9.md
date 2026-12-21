<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095227 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cemsidomide -> ROCK2 (`rock2_CHEMBL5095227`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing Schedule, Trial Status, and PK Gaps
- **Clinical Dosing Regimen (`CTGov`)**: Evaluated across `3` oncology trials (`NCT04756726` Phase 1/2 `n=224` in r/r MM/NHL; `NCT07284758` Phase 2 `n=100` with dexamethasone `40 mg QW`; `NCT07280013` Phase 1 `n=60` with elranatamab). Administered **orally once daily on an intermittent `14 days on / 14 days off` 28-day schedule** (`NCT07284758`). **OpenFDA returned 404** (investigational).
- **Human PK (`Cmax`, `%F`, `fu`, `t1/2`) & BBB**: None of the `3` CTGov trials have posted results (`hasResults=False`), and retrieved EuropePMC papers (`PMID:40045307`, `42809693`, `42912482`) do not print quantitative human `Cmax`, `%F`, `fu`, `t1/2`, or CSF/BBB measurements (`MW 469.54`, `ALogP 3.03`, `PSA 78.95 Å²`, `HBD 1`, `0` Ro5 violations).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL5095227`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.58`. Zero ChEMBL bioactivity records (`total_acts = 0`), zero `ROCK2` data, and zero `hERG` data; docking `-10.312 kcal/mol`.
- **Oncology Mechanism & Class Safety Blockers**: Acts as a next-generation **cereblon (CRBN) E3 ligase molecular glue degrader** that catalytically degrades hematopoietic transcription factors **IKZF1/IKZF3** (`NCT07280013`, `PMID:43166911`, `PMID:42912482`) and induces interferon-responsive immune remodeling (`PMID:43166911`). Literature highlights **thalidomide/IMiD-class CRBN teratogenicity, off-target neosubstrate degradation, and immunomodulatory/hematopoietic liabilities** (`PMID:42444470`, `PMID:42418534`), with long-term safety still undefined (`PMID:42912482`), explaining its restriction to `14d-on/14d-off` relapsed/refractory hematologic malignancy regimens.

## 3. Audit Conclusion
- Catalytic IKZF1/3 immune/hematopoietic degradation, CRBN teratogenicity and neosubstrate class risks, oncology-only `14d-on/14d-off` dosing, and zero ROCK2/human PK data enforce `PK_SAFETY_BLOCK`.
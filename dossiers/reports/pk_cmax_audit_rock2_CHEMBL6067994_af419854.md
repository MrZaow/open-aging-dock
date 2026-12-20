<!-- task_key=pk_cmax_audit:rock2_CHEMBL6067994 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vorbipiprant (`CR6086`) -> ROCK2 (`rock2_CHEMBL6067994`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Clinical Status, and Human PK Gaps
- **Clinical Development & Regimen**: Investigational oral selective **prostanoid EP4 receptor (`CHEMBL1836`) antagonist** (`CR6086` / `CR-6086`, `CHEMBL6067994`, `max_phase=2.0`; OpenFDA returned not found). Evaluated orally at **`30, 90, and 180 mg` twice daily** in a `248`-patient completed Phase II early rheumatoid arthritis trial (+ methotrexate, `NCT03163966`), a `28`-patient Phase Ib/IIa pMMR/MSS colorectal cancer trial (+ balstilimab, `NCT05205330`, `PMID:39620921`/`PMC11831105`), and the active Phase II UNICORN platform trial (`NCT05845450`).
- **Preclinical PK vs. Missing Human PK**:
  - In rats (`PMID:29490676`/`PMC5831858`), CR6086 showed **`fu = 0.0484` (`95.16%` PPB)** and oral `3–10 mg/kg` maintained unbound plasma levels `≥ rat EP4 Ki (36.2 ng/mL = 76.6 nM)` for `6–24 h`.
  - **Quantitative human plasma `Cmax`, oral `%F`, human `fu`, `t1/2`, and CSF/BBB PK were NOT published** in retrieved EuropePMC abstracts, `PMC11831105`, or ClinicalTrials.gov (`NCT03163966` has no posted results; `MW 472.51`, `ALogP 4.95`, `PSA 69.64 Å²`, `HBD 2`, `QED 0.62`).

## 2. ChEMBL Properties, Potency vs. ROCK2, and Safety Profile
- **ChEMBL (`CHEMBL6067994`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 472.51`, `ALogP 4.95`, `PSA 69.64`, `0` Ro5 violations, `QED 0.62`. **Zero ChEMBL bioactivity or ROCK2 records** exist (docking `-9.871 kcal/mol`, `md_verdict: null`).
- **On-Target Selectivity & Clinical Tolerability**: High affinity for human **EP4 (`Ki = 16.6 nM`, `IC50 = 22 nM` on PGE2-stimulated cAMP)** with no inhibition of EP1–EP3, COX-1/COX-2, or `>70` tested receptors/channels/transporters (`PMC5831858`). In Phase Ib/IIa mCRC (`NCT05205330`, `PMC11831105`), **`0` DLTs** occurred across `30–180 mg BID` (only `1/28` SAE attributed to vorbipiprant; `30 mg BID` selected for expansion; ALP increased `39%`, ALT/AST `18%` alongside anti-PD-1 balstilimab in liver-metastatic CRC).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` unique trials across `VORBIPIPRANT` and `CR6086` (`NCT03163966`, `NCT05205330`, `NCT05845450`); `0` aging trials.
- **Conclusion**: Despite tolerability up to `180 mg BID`, absence of published human `Cmax`/`%F`/`fu`/`t1/2`/BBB metrics and zero `ROCK2` bioactivity preclude verifying exposure over `ROCK2` (`PK_LOW_EXPOSURE`).
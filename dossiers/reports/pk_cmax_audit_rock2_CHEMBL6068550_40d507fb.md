<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068550 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GRT-6010 -> ROCK2 (`rock2_CHEMBL6068550`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 oral analgesic (`CHEMBL6068550`, `max_phase=2.0`, OpenFDA not found). Evaluated in a single registered trial (`NCT01485094`, `n=114`, peripheral neuropathic pain) as an **oral solution given once daily for `7` days** vs pregabalin and placebo; **terminated early after an unblinded interim analysis showed no added benefit** (Day 7 pain score change `-2.30` vs `-2.55` placebo).
- **Zero Human PK & Severe Physicochemical Liabilities**: **Human dose strength, plasma `Cmax`, oral `%F`, `t1/2`, `fu`, and CSF/BBB PK are completely unpublished** across EuropePMC (`0` compound-specific hits) and ClinicalTrials.gov. Physicochemically, `GRT-6010` violates two Lipinski rules (**`MW 507.65`, `ALogP 6.63`, `2` Ro5 violations**, `PSA 39.34 Å²`, `HBD 1`, **`QED 0.31`**), predicting very low aqueous solubility, high nonspecific plasma protein binding (`low fu`), and poor free-drug reachability.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL6068550`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral solution), `black_box_warning=0`, `withdrawn_flag=false`, `MW 507.65`, `ALogP 6.63`, `PSA 39.34`, `2` Ro5 violations, `QED 0.31`.
- **Targets vs. ROCK2**: **Zero experimental bioactivity records in ChEMBL (`tot_act=0`)** and zero `ROCK2` validation; docking `-10.107 kcal/mol` (`md_verdict: null`).
- **Clinical Safety (`NCT01485094`)**: In `7`-day dosing (`n=19` analyzed per arm), `0/19` SAEs occurred; non-serious AEs occurred in `16/19` (`84.2%`, identical to `16/19` placebo), including headache (`4/19`), dyspepsia (`3/19`), fatigue (`3/19`), dizziness (`3/19`), oropharyngeal pain (`3/19`), and hyperhidrosis (`3/19`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` terminated trial (`NCT01485094`), `0` in aging searches; zero `ROCK2` endpoints.
- **Conclusion**: Futility termination after 7 days, completely unpublished human PK, and severe physicochemical lipophilicity (`ALogP 6.63`, `MW 507.65`, `QED 0.31`) prevent confirmation of reachable free `ROCK2` exposure (`PK_LOW_EXPOSURE`).
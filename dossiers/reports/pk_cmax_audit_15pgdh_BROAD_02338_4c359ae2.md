<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02338 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: JNJ-37822681 -> 15-PGDH (`15pgdh_BROAD_02338`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally at **`10`, `20`, and `30 mg` BID** in 12-week Phase 2 schizophrenia trials (`NCT00728195`, `NCT01812642`, `PMID:22464973`), and `0.5–20 mg` SAD in FIH healthy volunteers (`PMID:21890591`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, Protein Binding)**:
  - Population PK across `378` subjects (`3` Phase I, `2` Phase II trials; `PMID:23754735`) showed two-compartment disposition, `11%` higher clearance in females, and food effects on absorption rate. `Cmax` increased slightly more than proportionally with dose while `AUC` was dose-proportional (`PMID:21890591`). Quantitative `%F` and human plasma protein binding `%` (`fu`) were not reported in retrieved abstracts.
  - At steady state (Day 4–5 of **`10 mg BID`**, `PMID:22773165`), human plasma concentrations spanned **`3.17 to 63.0 ng/mL` (`8.5–169 nM` total at MW `372.34 g/mol`)**, yielding striatal `D2` occupancy of `0–62%` (`EC50 = 26.0 ng/mL` [`69.8 nM`] steady state vs `18.5 ng/mL` [`49.7 nM`] single dose). PopPK predicted `65–80%` `D2` occupancy at `10 mg BID` and `>=80%` at `20–30 mg BID`, identifying **`10 mg BID` as the optimal tolerated dose** (`PMID:23754735`).
- **BBB Penetration**: High passive CNS permeability (`ALogP 3.85`, `PSA 41.05 A^2`, `HBD 1`), directly confirmed by human `[11C]raclopride` PET striatal occupancy (`PMID:22773165`, `PMID:40562708`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3234237`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.83`.
- **Targets vs. 15-PGDH**: Selective fast-dissociating **Dopamine D2 receptor antagonist** (`CHEMBL217`, `Ki = 158 nM`; `D3 Ki = 1,159 nM`, ChEMBL) and recently identified **neuronal `Kv7.2-5` potassium channel opener** (`PMID:40702669`). Zero experimental `15-PGDH` bioactivity (`2` potent ChEMBL records); docking `-10.085 kcal/mol` (`STABLE_BINDER`, `1.766 A`).
- **Safety / Dose Ceiling**: In `PMID:22464973` (`N=498`, `60%` completion), common AEs were **insomnia (`17%`)** and **akathisia (`13%`)** with dose-related extrapyramidal symptoms (EPS), and prolactin elevation began at `5 mg` (`PMID:21890591`). In cynomolgus monkeys, severe EPS-like signs occurred at low exposures without a safety margin (`PMID:24105799`), though weight/metabolic effects were minimal at `10 mg BID` (`-0.3 kg`, `PMID:23926573`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` completed Phase 2 schizophrenia studies (`NCT00728195`, `NCT01812642`); zero aging or `15-PGDH` trials.
- **Conclusion**: At the optimal `10 mg BID` clinical regimen, total plasma exposure is capped at `8.5–169 nM` (lower unbound), already near the `69.8 nM` `D2` `EC50` with EPS/akathisia and prolactin limiting escalation for unvalidated `15-PGDH` (`PK_LOW_EXPOSURE`).
<!-- task_key=pk_cmax_audit:maob_BROAD_01532 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Droperidol -> MAO-B (`maob_BROAD_01532`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `Droperidol`)**: **Parenteral only (`IM` or slow `IV`)**—maximum recommended initial dose `2.5 mg` (`+1.25 mg` increments) for perioperative/PONV use (`1 mg IV` in PONV RCTs, PMID:42603901, PMID:41345837). No oral formulation exists.
- **PK Parameters**: Onset occurs within `3–10 min` IM/IV, peaking by `30 min` with `2–4 h` sedation and residual alertness impairment up to `12 h` (OpenFDA). In a volunteer crossover study (`0.02 mg/kg` IV vs intranasal, PMID:30574300), intranasal `CL/F` was **`87.9 L/h`** and central `V1 = 18.2 L` with reduced bioavailability. **Quantitative human plasma `Cmax`, oral `%F`, and plasma protein binding `%` were not reported** in the legacy OpenFDA label or retrieved EuropePMC abstracts.
- **BBB Penetration**: Centrally active butyrophenone (`ALogP 3.68`, `PSA 58.10 Å²`, `HBD 1`) that readily crosses the BBB to produce neuroleptanalgesia and occasional acute coma (PMID:39137114).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1108`)**: Phase `4` (first approved `1970`), `oral=false`, `parenteral=true`, **`black_box_warning=1` (US cardiotoxicity)**, **`withdrawn_flag=true` (withdrawn in Indonesia, `2001`, serious cardiac adverse effects)**, `MW 379.44`, `ALogP 3.68`, `PSA 58.10`, `0` Ro5 violations, `QED 0.66`.
- **Targets vs. MAO-B**: Sub-nanomolar antagonist at **α1A-adrenergic (`Ki = 0.67 nM`)**, **5-HT2A (`Ki = 0.74 nM`)**, **D2 (`Ki = 0.80 nM`)**, and **D3 (`Ki = 0.94 nM`)** receptors (`pChEMBL 8.56–9.18`). **Zero experimental `MAO-B` bioactivity** in ChEMBL (`743` records); docking `-11.351 kcal/mol` (**`MARGINAL_BINDER`**, RMSD `3.305 Å`).
- **Safety Blockers (OpenFDA + EPMC)**: **FDA Black Box Warning** for **QTc prolongation, Torsades de Pointes (TdP), ventricular tachycardia, and sudden death** even at or below recommended doses (OpenFDA; PMID:42748473, PMID:39695417, PMID:42719802); **explicit warning against concomitant MAOIs** (OpenFDA); hypotension, extrapyramidal D2 blockade, and acute coma (PMID:39137114).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `42` total trials (`NCT05065567`, `NCT00445055`), `3` aging/delirium trials (`NCT00702442`, `NCT05068180`, `NCT05401058`); zero `MAO-B` trials.
- **Conclusion**: FDA Black Box Warning for fatal QT/TdP arrhythmias, `withdrawn_flag=true`, parenteral-only dosing, sub-nM D2/α1A/5-HT2A off-targets, and `MARGINAL_BINDER` MAO-B docking mandate `PK_SAFETY_BLOCK`.
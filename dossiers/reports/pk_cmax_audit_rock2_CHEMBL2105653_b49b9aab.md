<!-- task_key=pk_cmax_audit:rock2_CHEMBL2105653 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Setileuton -> ROCK2 (`rock2_CHEMBL2105653`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Development Termination, and PK Gaps
- **Clinical Trials & Termination**: Discontinued investigational oral **5-lipoxygenase (`5-LO`) inhibitor** (`MK-0633`, `MK0633`; OpenFDA `not_found_or_404`, development terminated per `PMID:34600839`). Evaluated in `6` CT.gov trials: Phase 2 chronic asthma (`NCT00404313`, `N=688`, `10, 50, 100 mg` PO QD x6 wk, **TERMINATED**), Phase 2 COPD (`NCT00418613`, `N=266`, `100 mg` PO QD x12 wk, completed), Phase 2 atherosclerosis (`NCT00421278`, `N=180`, `100 mg` PO, completed), and three Phase 1 pediatric asthma PK studies (`NCT00751413` `10–25 mg`, `NCT00646789` `50 mg`, `NCT00768170` `50 mg`, completed). **None of the `6` CT.gov trials posted study results**.
- **PK Parameters (%F, Cmax, fu, BBB)**: `PMID:24900191` describes `MK-0633` as orally bioavailable in a dog PK/PD model, but **zero numerical human `Cmax`, `AUC`, `%F`, `fu`/protein binding, `t1/2`, or CSF/BBB values** were reported in retrieved EuropePMC abstracts (`MW 463.39`, `ALogP 4.75`, `PSA 101.39 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2105653`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.31`.
- **Targets vs. ROCK2**: Inhibits **5-lipoxygenase (`CHEMBL215`) at `IC50 = 65.0 nM`** (`pChEMBL = 7.19`), optimized to minimize hERG affinity (`PMID:24900191`). Zero experimental `ROCK2` bioactivity across `12` ChEMBL records (docking `-10.469 kcal/mol`).

## 3. Audit Conclusion
- Clinical termination (`NCT00404313`, `PMID:34600839`), zero posted CT.gov PK/safety results, zero published human `Cmax`/`%F`/`fu` values, and zero ROCK2 potency establish `PK_LOW_EXPOSURE`.
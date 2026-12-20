<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02384 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ketanserin -> 15-PGDH (`15pgdh_BROAD_02384`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory Status & Clinical Regimen**: Never US FDA-approved (`OpenFDA` returned `404`; `CHEMBL51` `first_approval=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Marketed ex-US for hypertension/vascular disease at **`20–40 mg` orally QD or BID** (`40–80 mg/day`; PMID:6615685, PMID:2079001, PMID:2378791) or `10 mg` IV/IM (PMID:6812750, PMID:3792432).
- **Bioavailability (%F) & Clearance**: Oral absolute **`%F ≈ 50%`** (`range 27–69%` at `40 mg`, PMID:6617728; `46.8%`, `50.4%`, `55.5%` at `20, 40, 60 mg`, PMID:3792432) due to hepatic first-pass reduction to largely inactive `ketanserin-ol`. `Tmax = 0.5–4.0 h` (`1.2 h` steady state), `t1/2 = 9.6–17 h` (`28 h` in renal impairment, PMID:2378791), `Vss = 268 L`.
- **Total & Unbound Plasma Cmax**:
  - Single `40 mg` PO: **`Cmax = 193 ± 98.2 µg/L` (`488 nM` at MW `395.43 g/mol`)** (PMID:6617728).
  - Steady-state `40 mg` QD: **`Cmax = 137 ± 19.6 ng/mL` (`346.5 nM`)**, `Css = 13 ± 4.3 ng/mL` (`32.9 nM`) (PMID:6615685).
  - Plasma protein binding is **`94.0 ± 1.8%`** (PMID:6617728; ChEMBL albumin `93.2%`), giving `fu ≈ 0.06` and **unbound `Cmax = 20.8–29.3 nM`** (unbound `Css ≈ 2.0 nM`).
- **BBB Penetration**: `ALogP 2.42`, `PSA 75.17 Å²`, `HBD 1`; `40 mg` PO crosses the human BBB and centrally antagonizes `5-HT2A`-mediated LSD/psilocybin effects (PMID:21956447, PMID:30355445, PMID:36342343, `NCT04558294`), though direct human CSF concentrations were not retrieved.

## 2. ChEMBL Potency (`15-PGDH` vs. Primary Targets) and Safety Warnings
- **Direct Experimental `15-PGDH` Activity (`CHEMBL1293255`)**: In ChEMBL confirmatory qHTS (`CHEMBL1614038` / `CHEMBL1201862`), ketanserin showed `Active` inhibition at **`7,943.3 nM` (`pChEMBL = 5.10`)** and `Inconclusive` readings at `562.3 nM` and `39,810.7 nM` (docking `-10.367 kcal/mol`, `MARGINAL_BINDER`).
- **Exposure-to-Potency Gap**: Clinical unbound `Cmax` (`20.8–29.3 nM`) is **`270–380-fold` below** the `7,943.3 nM` active `15-PGDH` concentration.
- **On-Target Saturation & Cardiotoxicity**: Saturates **5-HT2A** (`Ki = 0.23–2.0 nM`), **H1** (`Ki = 2.0 nM`), **5-HT2C** (`IC50 = 2.7 nM`), **D4** (`Ki = 3.5 nM`), and **α1-adrenergic** (`Kd = 8.1 nM`) receptors, and blocks **hERG (`IC50 = 110 nM`, PMID:18574455)**, causing dose-dependent **QTc prolongation (`+17%`) and torsades de pointes** at `40 mg/day` (PMID:2432486, PMID:2079190, PMID:2079001).

## 3. ClinicalTrials.gov & Audit Conclusion
- `12` registered trials (`NCT04558294`, `NCT01329887`, `NCT06796361`; `1` aging/healthy `NCT04849013`), none for `15-PGDH` or geroprotection. Unbound exposure cannot reach the `7.94 µM` `15-PGDH` threshold without severe hERG/QTc arrhythmia and hypotensive liability.
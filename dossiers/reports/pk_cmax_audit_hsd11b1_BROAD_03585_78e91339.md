<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_03585 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Progesterone -> 11β-HSD1 (`hsd11b1_BROAD_03585`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral micronized progesterone capsules (`Prometrium`, OpenFDA) at `200 mg/day` at bedtime (`12 days/28-day cycle`) or `400 mg/day` for 10 days; IM injection `5–10 mg/day` (`Cmax 7, 28, 50 ng/mL` at `10, 25, 50 mg` IM; OpenFDA).
- **Bioavailability (%F) & Food Effect**: Absolute oral `%F` is not established in the US label; extensive hepatic first-pass metabolism yields pregnanediols and pregnanolones (`Tmax = 1.5–2.3 h`, `CL = 2,510 L/day`, food increases oral bioavailability; OpenFDA, PMID:42797393).
- **Total & Unbound Oral Cmax (Day 5 steady state, OpenFDA `Prometrium`)**:
  - `100 mg/day`: `Cmax = 17.3 ± 21.9 ng/mL` (**`55.0 nM`** at MW `314.47`)
  - `200 mg/day`: `Cmax = 38.1 ± 37.8 ng/mL` (**`121.2 nM`**)
  - `300 mg/day`: `Cmax = 60.6 ± 72.5 ng/mL` (**`192.7 nM`**)
  - Serum protein binding is **`96%–99%`** (`50%–54%` albumin, `43%–48%` transcortin/CBG; `fu = 0.01–0.04`, OpenFDA), yielding **unbound oral `Cmax` = `1.21–4.85 nM`** at `200 mg/day` (`1.9–7.7 nM` at `300 mg/day`) with extreme inter-individual variability (`SD ≈ mean`).
- **BBB Penetration**: Crosses the BBB (`ALogP 4.72`, `PSA 34.14 Å²`; PMID:18374402) and converts orally to sedative `GABA_A`-active allopregnanolone (`50 ng/mL` target requires `400–600 mg`, PMID:40699217, PMID:42454969); human CSF `Cmax` after oral dosing was not quantified in retrieved records.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL103`)**: Phase `4`, `oral=True`, `parenteral=True`, `topical=True`, `black_box_warning=1` (class hormone therapy warnings, PMID:42084927), `withdrawn_flag=False`, first approved `1976`, `MW 314.47`, `ALogP 4.72`, `PSA 34.14`, `0` Ro5 violations, `QED 0.70`.
- **Targets vs. 11β-HSD1**: Picomolar/low-nM agonist/ligand at **Progesterone receptor** (`CHEMBL208`, `EC50 = 0.1 nM`, `pChEMBL = 10.00`), **Mineralocorticoid receptor** (`CHEMBL1994`, `Kd = 0.39 nM`), **Androgen receptor** (`CHEMBL1871`, `Ki = 8.5 nM`), and **Glucocorticoid receptor** (`CHEMBL2034`, `Ki = 30.5 nM`). Zero experimental `HSD11B1` bioactivity in ChEMBL (`1,609` records) or EuropePMC; docking `-11.163 kcal/mol` (`MARGINAL_BINDER`, RMSD `3.021 Å`).
- **Safety**: Contraindicated in DVT, PE, stroke, MI, breast cancer, and liver disease; peanut oil allergen in `Prometrium` (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1,268` total trials (`188` in aging/menopause queries, e.g. `NCT01464697`, `NCT00319566`), none targeting `HSD11B1`.
- **Conclusion**: Unbound oral `Cmax` (`1.2–4.8 nM`) is inadequate to engage an unvalidated `MARGINAL_BINDER` `HSD11B1` off-target while saturating `PR` (`0.1 nM`) and `MR` (`0.39 nM`).
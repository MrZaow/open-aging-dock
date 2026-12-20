<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00586 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Basmisanil -> 15-PGDH (`15pgdh_BROAD_00586`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Tested orally in Phase 2 trials at **`120 mg` or `240 mg` BID** (`80–160 mg BID` in adolescents `12–13 y`; `NCT02024789`, `PMID:35123401`, `PMID:41983730`, `NCT02928393`). No US FDA label (OpenFDA `404`).
- **Bioavailability & IV Disposition**: BCS Class 2 lipophilic base (`MW 445.47 g/mol`, `ALogP 2.63`, `PSA 102.60 A^2`). Human IV PK (`0.1 mg` infusion) established **`CL = 7.26 L/h`** and **`Vss,b = 84 L`** (`PMID:36647756`). Oral absorption is dissolution-rate limited below `200 mg` and solubility-limited above `200 mg`, with positive food effects (`PMID:36678820`). Quantitative human `%F` and human plasma protein binding `%` (`fu`) were not reported in retrieved abstracts (`PMID:33833333` reported free/total plasma ratios corresponding to `~14%` in rat [`171 nM` free at `544 ng/mL`] and `~6.8%` in macaque [`156 nM` free at `1,024 ng/mL`]).
- **Human Plasma Cmax (`PMID:36678820`, Table 2 & Table 4)**:
  - `120 mg` granules (fasted): observed **`Cmax = 1,043 ng/mL` (`2.34 uM` total)**, `AUCinf = 16,010 ng*h/mL`, `Tmax = 3 h`.
  - `120 mg` granules (fed): observed **`Cmax = 1,513 ng/mL` (`3.40 uM` total)**, `AUCinf = 24,050 ng*h/mL`, `Tmax = 4 h` (`1.38x` Cmax food effect). Even at a conservative `5–10%` `fu`, unbound `Cmax` would span `~170–340 nM` (`~34 nM` at `1%`).
  - `660 mg` tablet: fasted `Cmax = 1,649 ng/mL` (`3.70 uM`); fed `Cmax = 3,787 ng/mL` (`8.50 uM`, `2.31x` food effect).
- **BBB Penetration**: Confirmed in healthy humans by `[11C]-Ro 15-4513` PET showing maximum `GABA_A-alpha5` receptor occupancy and quantitative EEG spectral shifts (`~4 Hz` increase, `~20 Hz` decrease; `PMID:33833333`, `PMID:35123401`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3681419`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.59`.
- **Targets vs. 15-PGDH**: Ultra-potent **`GABA_A-alpha5` negative allosteric modulator** (`CHEMBL2094122` / `CHEMBL5112`, `Ki = 4.4–5.0 nM`, `>90-fold` selective over `alpha1/2/3` `Ki = 489–985 nM`; `PMID:33833333`). Zero experimental `15-PGDH` bioactivity in ChEMBL (`8` potent records); docking `-10.03 kcal/mol` (`STABLE_BINDER`, `1.642 A`).
- **Safety**: Well tolerated across 6-month Phase 2 trials in Down syndrome (`NCT02024789`, `PMID:35123401`: GI `21.8–26.3%` vs `31.0%` PBO; nervous system `22.8–23.6%` vs `24.1%` PBO; no epileptiform EEG abnormalities) and CIAS (`PMID:41983730`), though `240 mg BID` had `14%` premature discontinuation vs `5.2%` PBO (`PMID:35123401`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `13` trials (`NCT02024789`, `NCT02194244`, `NCT01436955`, `NCT07846215`; `NCT02928393` low enrollment; `NCT05307679` sponsor decision, not safety).
- **Conclusion**: Multi-micromolar human oral exposure (`3.40–8.50 uM` total `Cmax`), proven BBB entry, and 6-month chronic tolerability support `PK_REACHABLE_CHRONIC`, noting `GABA_A-alpha5` saturation (`4.4 nM`) and unvalidated `15-PGDH` potency.
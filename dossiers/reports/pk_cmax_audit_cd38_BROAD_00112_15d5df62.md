<!-- task_key=pk_cmax_audit:cd38_BROAD_00112 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: 9-Aminocamptothecin -> CD38 (`cd38_BROAD_00112`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma PK
- **Clinical Dosing Regimen**: Oral colloidal dispersion (`9-ACCD`, `PMID:12796369`, `MTD = 0.63 mg/m²/day`, DLT at `0.7 mg/m²/day`; PEG-1000 capsules `0.25–1.5 mg/m²/day`, `PMID:10340914`), or 72-h continuous IV infusion q14d (`RP2D = 35 µg/m²/h` w/o G-CSF or `47 µg/m²/h` w/ G-CSF, `PMID:8648379`; `1,100 µg/m²/day`, `PMID:11561692`) or 24-h IV infusion (`1.65 mg/m²` weekly, `PMID:9508199`). OpenFDA label: not found.
- **%F, Clearance, and Exposure**:
  - Oral `9-ACCD` (`PMID:12796369`): mean **`%F = 68.1 ± 36.4%`**, `t1/2 = 1.2 ± 1.2 h`, `Vd = 17.7 ± 20.6 L/m²`; PEG capsules showed `99%` interpatient CV and `>90%` lactone-to-carboxylate hydrolysis (`PMID:10340914`, `PMID:24297599`: only `14%` active lactone at pH 7.4).
  - IV 72-h infusion (`PMID:8648379`, `PMID:9193345`, `PMID:9654111`): active lactone represented only **`8.7 ± 4.7%`** of total plasma drug, giving **`Css` active lactone = `0.89–10.6 nmol/L` (`0.89–10.6 nM`)** (`t1/2 = 4.47 h` lactone / `8.38 h` total; `CL = 24.5 L/h/m²`; total `Css = 76.5 nM` w/o anticonvulsants vs `25.3 nM` w/ anticonvulsants). Unbound `fu` not reported.
- **BBB/CSF Penetration**: Poor CNS penetration in nonhuman primates (**`AUC_CSF:AUC_P = 3.5 ± 2.1%`**, `PMID:9554590`); `0/18` (`0%`) responses in newly diagnosed GBM (`PMID:11302251`). Also an **ABCG2 (`BCRP`) efflux substrate** (`PMID:16505951`, `PMID:10493507`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL274070`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 363.37`, `ALogP 1.66`, `PSA 107.44`, `Ro5=0`, `QED 0.39`.
- **Targets vs. CD38**: **DNA topoisomerase I (`CHEMBL1781`) inhibitor (`IC50 = 110 nM`)** with **low-nM pan-cytotoxicity** (`HepG2 IC50 = 3.5 nM`, `COLO 205 = 6.6 nM`, `BJ = 7.18 nM`, `HT-29 = 7.4 nM`, `L1210 = 12.0–12.7 nM`). Zero `CD38` bioactivity in ChEMBL; docking `-10.915 kcal/mol` (`STABLE_BINDER`, `RMSD 0.924 Å`).
- **Safety Blockers**: Severe, `Css`-correlated myelosuppression (`R² = 0.77` for neutropenia in `PMID:9193345`; `46%` Grade 3/4 neutropenia, `21%` thrombocytopenia, `1` possible treatment-related death in `PMID:15589582`; **`33%` Grade 4 thrombocytopenia and `3/12` sepsis deaths** causing early termination in `PMID:11561692`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` unambiguous oncology trials (`NCT00003548`, `NCT00251368`, `NCT00001427`, `NCT00002745`, etc.); zero CD38 or aging studies.
- **Conclusion**: Lethal cytotoxic myelosuppression/sepsis and sub-11 nM active lactone exposure enforce `PK_SAFETY_BLOCK`.
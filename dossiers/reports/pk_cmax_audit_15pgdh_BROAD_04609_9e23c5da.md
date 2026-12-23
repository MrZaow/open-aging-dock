<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04609 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Verdinexor (KPT-335) -> 15-PGDH (`15pgdh_BROAD_04609`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status**: Investigated in 1 terminated human Phase 1 healthy-volunteer trial (`NCT02431364`, terminated for administrative reasons; `N=33`) and FDA-approved strictly for canine lymphoma (`PMID:43124721`, `PMID:30143046`), with no human FDA label (OpenFDA `404`).
- **Human PK (`NCT02431364`, `5, 10, 20, 40 mg` oral tablets on Days 1 & 3)**:
  - **`5 mg`**: Day 1/3 `Cmax = 27.8 / 24.8 ng/mL` (`62.8 / 56.1 nM` total at `MW 442.32`), `AUC0-inf = 235 / 218 ng*h/mL`, `t1/2 = 6.6 / 7.3 h`, `Cl/F = 0.32–0.35 L/h/kg`.
  - **`10 mg`**: Day 1/3 `Cmax = 65.0 / 56.2 ng/mL` (`147 / 127 nM`), `AUC0-inf = 499 / 491 ng*h/mL`, `t1/2 = 8.0–8.3 h`.
  - **`20 mg`**: Day 1/3 `Cmax = 122 / 116 ng/mL` (`276 / 262 nM`), `AUC0-inf = 991 / 1,052 ng*h/mL`, `t1/2 = 8.7–9.0 h`.
  - **`40 mg`**: Day 1/3 `Cmax = 212 / 252 ng/mL` (`479 / 570 nM` total), `AUC0-inf = 2,137 / 2,141 ng*h/mL`, `Tmax = 3–4 h`, `t1/2 = 7.7–7.8 h`, `Cl/F = 0.32–0.33 L/h/kg`, `Vd/F = 3.5–3.7 L/kg`, accumulation ratio `1.0–1.2`.
  - Human `%F` and `fu` are unreported; feline absolute `%F` was `71–76%` for tablets at `1 mg/kg` and `28.9–44.7%` for capsules (`PMID:40376099`).
- **BBB**: `MW 442.32`, `ALogP 3.99`, `PSA 84.73 A^2`, `HBD 2` allow CNS distribution; no human CSF PK published.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3545187`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.35`, `0` hERG records.
- **Cytotoxicity & Target Margin**: Potent **XPO1/CRM1 nuclear export inhibitor (`EC50 = 24.0 nM`)** with **narrowly matched human Jurkat T-cell cytotoxicity (`EC50 = 27.0 nM`, Selectivity Ratio `1.1`)**, **`SH-SY5Y` antiproliferative `IC50 = 300 nM`**, `SK-N-BE(2) IC50 = 1,400 nM`, and canine lymphoma `IC50 = 2–42 nM` (`PMID:24503695`) / `89.8–418 nM` (`PMID:40872651`). Zero `15-PGDH` bioactivity (`5` potent records); docking `-10.789 kcal/mol` (`MD=None`).
- **Safety**: Even `5 mg` human `Cmax` (`62.8 nM`) exceeds `Jurkat` `EC50` (`27 nM`) by `2.3x`, and `40 mg` (`570 nM`) exceeds `Jurkat` (`21x`) and `SH-SY5Y` (`1.9x`). Although `0` TESAEs occurred with `2`-dose intermittent administration in `NCT02431364` (`TEAEs: 6/6 [5 mg], 3/6 [10 mg], 4/6 [20 mg], 5/6 [40 mg]` vs `5/8` PBO), XPO1 blockade causes SINE-class GI toxicity, anorexia, fatigue, and thrombocytopenia (`PMID:26926685`, `PMID:30143046`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` terminated Phase 1 trial (`NCT02431364`); `0` `15-PGDH`/aging trials.
- **Conclusion**: `27 nM` human T-cell cytotoxicity (`SI = 1.1` vs `XPO1`), `300 nM` `SH-SY5Y` neuroblastoma growth arrest, and `NCT02431364` termination block chronic/repurposing exposure (`PK_SAFETY_BLOCK`).
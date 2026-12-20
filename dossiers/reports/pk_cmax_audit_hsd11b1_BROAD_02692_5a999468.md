<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_02692 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Medroxyprogesterone -> 11β-HSD1 (`hsd11b1_BROAD_02692`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral `2.5–10 mg/day` (HRT, amenorrhea, or IVF suppression, OpenFDA, PMID:41473559); IM depot `150 mg` every 3 months (OpenFDA).
- **Bioavailability (%F) & Absorption**: Absolute oral `%F` has not been established in humans (OpenFDA oral label; low and variable oral `%F` due to intestinal CYP3A4 metabolism, PMID:32806503; food increases oral `Cmax` `50%–70%` and `AUC` `18%–33%`, OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA oral label, GC-MS in postmenopausal women)**:
  - Single oral `20 mg` fasted (`n=20`): `Cmax = 1.01 ± 0.599 ng/mL` (`2.61 nM` at MW `386.53` as MPA), `Tmax = 2.65 h`, `t1/2 = 12.1 h`.
  - Steady-state oral `10 mg/day` × 7 days (`n=30`): **`Cmax = 0.71 ± 0.35 ng/mL` (`1.84 nM`)**, `AUC0-inf = 6.01 ng·h/mL`, `t1/2 = 16.6 h` (`1–7 ng/mL` = `2.6–18.1 nM` after `150 mg` IM).
  - Plasma protein binding is **`~90%`** oral (`86%` IM, albumin, `fu = 0.10`, OpenFDA) -> **unbound oral steady-state `Cmax = 0.18 nM` (`184 pM`)**.
- **BBB / CSF Penetration**: Crosses the BBB (`ALogP 4.66`, `PSA 60.44 Å²`; central respiratory stimulant effect in COPD, PMID:40065288), though human CSF concentrations are unquantified.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL717`)**: Phase `4`, `oral=true`, `parenteral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `1959`, `MW 386.53`, `ALogP 4.66`, `PSA 60.44`, `0` Ro5 violations, `QED 0.65`.
- **Known Targets vs. 11β-HSD1**: Picomolar **PR (`CHEMBL208`)** agonist (`EC50 = 0.1 nM`, `pChEMBL = 10.00`), **AR (`CHEMBL1871`)** ligand (`Kd = 1.0 nM`), and glucocorticoid receptor agonist (PMID:43123224). Zero `HSD11B1` (`CHEMBL4235`) bioactivity across `626` ChEMBL records; docking `-10.957 kcal/mol` (`STABLE_BINDER 1.971 Å`, in silico only in PMID:37255841).
- **Safety Warnings**: Oral/IM FDA **Boxed Warnings** for **cardiovascular events (DVT, PE, stroke, MI), invasive breast cancer, probable dementia (`≥65 y` in WHIMS)** in estrogen+MPA therapy, and **bone mineral density loss** (OpenFDA), plus meningioma association (PMID:42258618) and GR-mediated adrenal/tissue toxicity (PMID:43123224).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `237` total trials (`41` aging/menopause/AD searches, e.g., `NCT00066157`, `NCT00319566`); zero `HSD11B1` endpoints.
- **Conclusion**: Sub-nanomolar unbound oral exposure (`0.18 nM`) cannot engage unvalidated `HSD11B1` while saturating `PR` (`0.1 nM`), alongside severe endocrine, VTE, BMD, and WHIMS dementia risks.
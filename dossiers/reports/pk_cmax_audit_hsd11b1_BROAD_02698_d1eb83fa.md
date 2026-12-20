<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_02698 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Megestrol Acetate -> 11β-HSD1 (`hsd11b1_BROAD_02698`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `400–800 mg/day` oral suspension (recommended initial dose `800 mg/day`, OpenFDA; nanocrystalline suspension `625 mg/day` in `PMID:42871009`).
- **Bioavailability (%F) & Elimination**: Conventional tablets/suspensions exhibit variable oral bioavailability (enhanced by nanocrystalline `MA-ES` formulation, PMID:40530154); radiolabeled mass balance (`4–90 mg`) recovered `66.4%` in urine and `19.8%` in feces (`86.2%` total, OpenFDA). Plasma protein binding `%` and absolute `%F` are not quantified in the OpenFDA label.
- **Human Plasma Cmax (OpenFDA)**: In cachectic AIDS patients (`800 mg/day` × 21 days), HPLC-specific Day 21 steady-state **`Cmax = 753 ± 539 ng/mL` (`1.96 µM` at MW `384.52`)**, `AUC = 10,476 ng·h/mL`, `Tmax = 5 h`. In HIV+ subjects (`750 mg/day` × 14 days), **`Cmax = 490 ± 238 ng/mL` (`1.27 µM`)**, `Cmin = 202 ng/mL` (`525 nM`), `Tmax = 3 h`.
- **BBB Penetration**: Lipophilic (`ALogP 4.58`, `PSA 60.44 Å²`, `HBD 0`), consistent with central HPA-axis and appetite modulation, though human CSF PK is uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1201139`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, approved `1971`, `MW 384.52`, `ALogP 4.58`, `PSA 60.44`, `0` Ro5 violations, `QED 0.65`.
- **Target Pharmacology vs. 11β-HSD1**: Potent **Progesterone receptor** agonist (`Ki = 1.44 nM`, `IC50 = 11.0 nM`, `pChEMBL = 7.96–8.84`), **Glucocorticoid receptor (GR)** ligand (`Ki = 8.77 nM`, `IC50 = 19.0 nM`, `pChEMBL = 7.72–8.06`), and **Androgen receptor** ligand (`Ki = 20 nM`, `IC50 = 30 nM`). Zero experimental `HSD11B1` activity in ChEMBL (`8` records); docking `-11.273 kcal/mol` (`STABLE_BINDER`, `RMSD 2.245 Å`).
- **Safety Blockers & Mechanistic Paradox**: OpenFDA Warnings document **overt Cushing's syndrome, new-onset/exacerbated diabetes mellitus, HPA-axis suppression / adrenal insufficiency** (`NCT00575029`, PMID:34074479, PMID:43047515), **fetal harm / pregnancy contraindication**, and `14%` impotence at `800 mg/day`; clinical cachexia studies confirm weight gain without muscle/survival benefit (PMID:27858548). Direct `GR` agonism (`Ki 8.8 nM`) directly opposes 11β-HSD1 inhibition.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `127` total (`13` aging/adrenal/cachexia: `NCT00503516` terminated dementia, `NCT00575029` adrenal suppression, `NCT07168226`); zero `HSD11B1` trials.
- **Conclusion**: High-dose glucocorticoid-mimetic toxicity (Cushing's, diabetes, adrenal suppression) and functional antagonism of 11β-HSD1 biology mandate `PK_SAFETY_BLOCK`.
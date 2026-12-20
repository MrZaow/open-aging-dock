<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095229 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Bezuclastinib -> ROCK2 (`rock2_CHEMBL5095229`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human Plasma PK
- **Clinical Development & Regimen**: Investigational Phase 3 oral type I KIT inhibitor (`CGT9486` / `PLX9486`, `CHEMBL5095229`, `max_phase=3.0`, OpenFDA not found). Evaluated continuously in 28-day cycles at `100 mg` PO QD in nonadvanced systemic mastocytosis (Summit `NCT05186753`, `PMID:43112375`), `250–1,000 mg` PO QD or `500 mg` BID in Phase 1/2 solid tumors (`NCT02401815`, RP2D `1,000 mg`), and `600 mg` QD + sunitinib in GIST (`NCT06208748`, `NCT05208047`).
- **Human Plasma Cmax & Half-Life (`NCT02401815`)**: Steady-state Day 15 total plasma `Cmax` reached **`869 ng/mL` (`2.62 µM` at MW `331.38`)** at `250 mg QD`, **`1,010 ng/mL` (`3.05 µM`)** at `350 mg QD`, **`714 ng/mL` (`2.15 µM`)** at `500 mg QD`, **`1,060 ng/mL` (`3.20 µM`)** at `1,000 mg QD`, and **`1,150 ng/mL` (`3.47 µM`)** at `500 mg BID` (Day 1 `Cmax = 331–558 ng/mL`). Day 15 `AUC0-24 = 15,400–24,800 ng·h/mL`, `Tmax = 3–9 h`, and elimination **`t1/2 = 75.4 h`** (measured at `350 mg`).
- **PK Gaps & BBB**: Absolute oral `%F`, human plasma protein binding (`fu`), and CSF/brain penetration were not reported in retrieved EuropePMC abstracts or ClinicalTrials.gov results (`MW 331.38`, `ALogP 3.82`, `PSA 86.46 Å²`, `HBD 3`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5095229`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 331.38`, `ALogP 3.82`, `PSA 86.46`, `0` Ro5 violations, `QED 0.53`.
- **Targets vs. ROCK2**: Selective mutant `KIT D816V` TKI (`KIT Ki = 5,500 nM`, `pChEMBL = 5.26` in ChEMBL). Zero experimental `ROCK2` bioactivity in ChEMBL (`1` total record) or EuropePMC; docking `-9.953 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: In Phase 2 Summit (`100 mg QD`, `n=119` vs `60` placebo, `PMID:43112375`), **Grade ≥3 AEs occurred in `22.0%` vs `10.0%`**, hair color changes occurred in **`69.5%`** (c-KIT stem-cell toxicity), and **elevated aminotransferases led to `5.9%` treatment discontinuation** (without bilirubin/coagulation abnormalities). In `NCT02401815` (`250–1,000 mg`), SAEs occurred in `7/24` (`29.2%`, including GI/hemorrhoidal hemorrhage and small intestinal obstruction), and PEAK (`PMID:42690334`) reported increased Grade ≥3 toxicity.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `8` total trials (`NCT05208047`, `NCT05186753`, `NCT04996875`, `NCT02401815`, `NCT06208748`), `0` in aging-filtered searches; zero `ROCK2` endpoints.
- **Conclusion**: Hepatotoxic transaminase discontinuations (`5.9%`), `22.0%` Grade ≥3 AEs, `69.5%` hair depigmentation, and `29.2%` SAEs at `2.15–3.47 µM` Cmax regimens block chronic geroprotective `ROCK2` use (`PK_SAFETY_BLOCK`).
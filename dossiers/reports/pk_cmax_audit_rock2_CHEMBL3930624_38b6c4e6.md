<!-- task_key=pk_cmax_audit:rock2_CHEMBL3930624 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Fluzoparib (Fuzuloparib / SHR3162) -> ROCK2 (`rock2_CHEMBL3930624`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Approved in China (`AiRuiYi`, `PMID:34118019` / `PMC8380563`) at **`150 mg` orally twice daily** (reduced to `50 mg` with moderate CYP3A4 inhibitors; Phase 3 `NCT06954584`, `NCT06188455`; OpenFDA `not_found_or_404`).
- **Clearance, PPB, & PK (`PMID:34118019`, `PMID:34851444`, `PMID:41945076`)**: Single-dose `Cmax` and `AUC0-t` increase dose-proportionally across `10–150 mg`, with a **`1.86` accumulation ratio** after `13` days at `150 mg BID`, **`Tmax = 3 h`** fasted (`6 h` fed, no significant AUC change), **`Vd = 34.6 L`**, and multiple-dose **`t1/2 = 9.14 h`**. Human **plasma protein binding is `74.3%–81.6%`** (`fu = 0.184–0.257`) across `20–2,000 ng/mL`. Eliminated `59.1%` in urine (`15.8%–16.8%` unchanged) and `44.2%` in feces; mainly metabolized by **CYP3A4** (itraconazole increases `Cmax`/`AUCinf` `+51.0%`/`+381%`; fluconazole `+32.4%`/`+109.6%`; rifampicin reduces `AUCinf` to `10.4%`). Severe renal impairment doubles simulated `AUC0-t` (`2.01-fold`, `PMID:41945076`). Absolute `%F` and numerical human `Cmax` (`ng/mL`) were not printed in retrieved abstracts/XML.
- **BBB Penetration**: Moderate polarity (`MW 472.40`, `ALogP 2.92`, `PSA 96.77 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.46`); no human CSF PK data retrieved.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3930624`)**: `max_phase=3.0`, `oral=false` (unflagged approved oral in China), `black_box_warning=0`, `withdrawn_flag=false`.
- **Targets vs. ROCK2**: Potent **PARP1 (`CHEMBL3105`) inhibitor (`IC50 = 1.46 nM`, `pChEMBL = 8.84`)**. Zero experimental `ROCK2` or `hERG` bioactivity in ChEMBL (`23` records; docking `-11.188 kcal/mol`).
- **Safety Blockers**: In `294` pooled ovarian cancer patients at `150 mg BID` (`PMID:34118019`), **`40.5%` experienced Grade ≥3 hematologic AEs**—anemia (`25.5%`), thrombocytopenia (`13.3%`), neutropenia (`10.5%`), leukopenia (`9.9%`), and lymphocytopenia (`5.1%`). Grade ≥3 TRAEs occurred in `40.5%` monotherapy / `61.5%` + apatinib (`NCT04517357`, `PMID:43021375`), `51.3%` + abiraterone (`NCT04108247`, `PMID:42351007`), and `21.0%` prospectively (`PMID:40854744`), with fatal therapy-related AML-M5 after `22` months (`PMID:43172306`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `106` total trials (`3` in aging filter: `NCT06074692`, `NCT07382713`, `NCT06188455`), all oncology-focused.
- **Conclusion**: Cytotoxic `1.46 nM` PARP1 myelosuppression (`40.5%` Grade ≥3 hematologic AEs) and therapy-related AML risk mandate `PK_SAFETY_BLOCK`.
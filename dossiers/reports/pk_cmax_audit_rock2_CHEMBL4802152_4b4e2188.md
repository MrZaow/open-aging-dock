<!-- task_key=pk_cmax_audit:rock2_CHEMBL4802152 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Senaparib (IMP4297 / Sepalna) -> ROCK2 (`rock2_CHEMBL4802152`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Approved in China in Jan 2025 (`Sepalna`, `PMID:42761077` / `PMC13585939`, `PMID:40736646`) for advanced ovarian cancer maintenance at **`100 mg` orally once daily** (dose-reduced to `80/60/40 mg` for AEs; `20` CT.gov trials; OpenFDA `not_found_or_404`).
- **Verified Human Plasma PK (`PMID:36239914` / `PMC9617823`, `PMID:37338150` / `PMC10712727`, `MW = 478.46 g/mol`)**:
  - **Healthy Volunteers (`100 mg` single dose, `PMID:36239914`)**: Fasted (`n=16`) **`Cmax = 1,680 ± 268 ng/mL` (`3.51 µM`)**, `AUC0-inf = 10,700 ± 2,530 h·ng/mL`, `Tmax = 2.00 h`, `t1/2 = 8.66 ± 3.67 h`, `CL/F = 9.82 L/h`, `Vz/F = 120 L`. High-fat meal (`n=15`) reduced `Cmax` `-24%` (`1,300 ng/mL`, `Tmax = 5.00 h`) and raised `AUC0-inf` `+28%` (`13,900 h·ng/mL`).
  - **Cancer Patients (`100 mg` single dose, `PMID:36239914`)**: **`Cmax = 3,195.00 ± 1,020.62 ng/mL` (`6.68 µM`, Chinese)** and **`2,401.67 ± 896.33 ng/mL` (`5.02 µM`, Australian)** (`AUC0-inf = 39,338` and `29,542 h·ng/mL`). In Phase I (`2–120 mg QD`, `PMID:37338150`), exposure was proportional from `2–80 mg` and saturated at `80–120 mg`, with `t1/2 = 5.1–24.3 h`, `CL/F = 1.0–6.3 L/h`, `Vz/F = 15.5–88.7 L`, and minimal QD accumulation (`AR = 1.1–1.5`).
  - **CYP3A4 DDI & Missing %F/fu**: Strong CYP3A4 inhibitor itraconazole raised `Cmax`/`AUC` `+79%`/`2.8-fold`, while rifampicin reduced `Cmax`/`AUC` `-59%`/`-83%` (`PMID:36458825`). Human `%F` (`68.5%` in dogs), `fu`, and CSF PK are unpublished (`ALogP 1.77`, `PSA 104.19 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4802152`)**: `max_phase=2.0` (`approved` in China `2025`), `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.48`, **`0` bioactivity records** (`0` `ROCK2`/`hERG`; docking `-10.364 kcal/mol`), annotated as **PARP1 (`CHEMBL3105`) / PARP2 (`CHEMBL5366`) inhibitor**.
- **Safety Blockers**: In Phase 3 **FLAMES** (`NCT04169997`, `N=404`, `PMID:38750351`), **Grade ≥3 TEAEs occurred in `66%` (`179/271`)** vs `20%` (`27/133`) placebo. In Phase I (`PMID:37338150`, `N=57`), TRAEs included **anemia (`80.9%`, `21.1%` Grade ≥3)**, **WBC decreased (`43.9%`)**, **platelets decreased (`28.1%`)**, `21.1%` SAEs (`12.3%` drug-related), and `10.5%` discontinuations. Network meta-analysis (`PMID:42432595`) found **significantly lower SAE odds with olaparib (`OR 0.21`) and pamiparib (`OR 0.14`) vs senaparib**.

## 3. Audit Conclusion
- Cytotoxic PARP1/2 myelosuppression (`66%` Grade ≥3 TEAEs in FLAMES, `80.9%` anemia, elevated SAE risk vs peer PARPi) mandates `PK_SAFETY_BLOCK`.
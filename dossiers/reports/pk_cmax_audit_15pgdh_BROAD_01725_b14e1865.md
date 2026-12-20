<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01725 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Etrasimod -> 15-PGDH (`15pgdh_BROAD_01725`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Regimen (OpenFDA `Velsipity`)**: FDA-approved in `2023` (superseding `Phase 3` input tag); recommended dose is **`2 mg` orally once daily**, with or without food.
- **Bioavailability (%F) & Kinetics**: Absolute `%F` is not established in the US label (`82%` fecal and `5%` urinary radioactive recovery; `11%` unchanged in feces). `Tmax ~ 4 h`, `t1/2 ~ 30 h` (`28.1–37.9 h` in healthy Chinese adults, PMID:40529495), `CL/F ~ 1 L/h`, `Vd/F = 66 L`, `2–3-fold` accumulation by Day 7, food-independent (OpenFDA). Hepatic clearance falls in Child-Pugh B/C (`+29%`/`+57%` total AUC, unchanged unbound AUC, OpenFDA; PBPK modeling PMID:39771519); fluconazole increases AUC `84%`.
- **Total & Unbound Plasma Cmax (OpenFDA)**: At `2 mg QD`, mean (SD) steady-state **`Cmax = 113 (27.5) ng/mL` (`247 nM` at MW `457.49`)** and `AUC_tau = 2,162 ng·h/mL`. Plasma protein binding is **`97.9%`** (`fu = 0.021`, OpenFDA; `98%` PMID:38051804), yielding **steady-state unbound `Cmax = 5.19 nM`**.
- **BBB Penetration**: Highly lipophilic (`ALogP 6.93`, `PSA 62.32 Å²`), with class-related PRES warnings (OpenFDA) and FAERS nervous/eye AE signals (PMID:42629668), though quantitative human CSF PK was absent in retrieved abstracts.

## 2. ChEMBL Properties, Potency, and Safety Ceiling
- **ChEMBL (`CHEMBL3358920`)**: Phase `4` (`2023`), `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 457.49`, `ALogP 6.93`, `PSA 62.32`, `1` Ro5 violation, `QED 0.42`.
- **Primary Target vs. 15-PGDH**: Picomolar **Sphingosine-1-phosphate receptor 1 (`S1PR1`, `CHEMBL4333`) agonist (`EC50 = 0.04 nM`, `IC50 = 1.88 nM`, `pChEMBL = 10.40`)** and **S1PR5 agonist (`EC50 = 24.4 nM`)**. **Zero experimental `15-PGDH` bioactivity** in ChEMBL (`203` records; `17` at `pChEMBL >= 5`); docking `-10.486 kcal/mol` (`STABLE_BINDER`, RMSD `2.395 Å`).
- **Dose Ceiling & Safety (OpenFDA + EPMC)**: At `2 mg QD`, `5.2 nM` free drug already exceeds `S1PR1 EC50` by `~130x`, causing **reversible peripheral lymphopenia / infection risk (5-week post-stop monitoring), first-dose bradyarrhythmia/AV conduction delays (PMID:40529495), liver enzyme elevations, macular edema, hypertension, and contraindication in recent MI/stroke/heart failure** (OpenFDA; ELEVATE UC PMID:42864953; older-adult UC underrepresentation PMID:42704602; immune hemolysis case PMID:42495480).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `34` total trials (`NCT04176588`, `NCT03139032`, `NCT04682639`), `8` matching aging search (`NCT05956002`, `NCT07782242`); zero `15-PGDH` or longevity trials.
- **Conclusion**: Ultra-low unbound steady-state `Cmax` (`5.2 nM`) combined with a strict `0.04 nM` S1PR1 immunosuppressive/cardiac dose ceiling precludes engaging unvalidated `15-PGDH` (`PK_LOW_EXPOSURE`).
<!-- task_key=pk_cmax_audit:cd38_BROAD_02809 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MK-2206 -> CD38 (`cd38_BROAD_02809`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Oral PK, and BBB Profile
- **Development & Regimen**: Unapproved Phase 2 oral allosteric pan-AKT inhibitor (OpenFDA not found), dosed orally at **`45–60 mg` QOD** (`MTD 60 mg`) or **`135–200 mg` QW** (`MTD 200 mg`) / `200 mg` BIW (`PMC4515243`, `PMID:41609418`, `PMID:37947157`).
- **Human Plasma Cmax & PK**: From Phase 1 Japanese PK (`PMC4515243` Table 3): `45 mg` QOD Day 27 steady-state **`Cmax = 214 nM`** (`t1/2 = 79.6 h`, `Tmax = 6.0 h`); `60 mg` QOD SS **`Cmax = 277 nM`** (`t1/2 = 71.8 h`); `135 mg` QW SS **`Cmax = 244 nM`** (`t1/2 = 69.3 h`); `200 mg` QW SS **`Cmax = 571 nM`** (`t1/2 = 75.6 h`, `AUC0-168 = 37,600 nM·h`). In biliary cancer (`200 mg` QW, `PMC4894406`), first-dose mean **`Cmax = 114 ± 41.2 ng/mL` (`280 nM`)**, `t1/2 = 58 h`, `CL/F = 16.5 L/h/m²`. Eliminated via CYP3A4 oxidation and glucuronidation; **P-gp (`ABCB1`) substrate**. Human `%F`, `fu`, and CSF concentrations were not quantitatively reported (`PMID:41832345` shows murine orthotopic glioma activity).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1079175`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 407.48`, `ALogP 4.24`, `PSA 89.07 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.47`.
- **On-Target AKT Potency vs. CD38**: Selective **AKT1 (`IC50 = 8.0 nM`)**, **AKT2 (`12.0 nM`)**, and **AKT3 (`65.0 nM`)** inhibitor. Zero `CD38` bioactivity across `502` ChEMBL records (`STABLE_BINDER` docking `-10.569 kcal/mol`, `RMSD 1.819 Å`).
- **Safety Blockers**: `214–571 nM` plasma exposures deeply saturate `8–12 nM` AKT1/2, driving **severe Grade ≥3 cutaneous toxicity (`38%` Grade ≥3 skin toxicity forcing high withdrawal in `NCT01251861`/`PMID:41609418`; `38%` Grade 3 rash in `PMID:37947157`; erythema multiforme DLTs at `200 mg` QW in `PMC4515243`)**, **hyperglycemia / elevated C-peptide / HbA1c** (`Grade 3/4` DLT), **mucositis/stomatitis**, **Grade 3/4 lymphopenia/neutropenia**, and **ALT elevation** (`PMC4515243`, `PMID:24664955`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `50` total oncology trials (`2` in aging queries); zero `CD38` or geroprotection trials.
- **Conclusion**: Severe Grade ≥3 skin rash/erythema multiforme, metabolic hyperglycemia, mucositis, and cytopenias from `8–12 nM` AKT1/2 saturation enforce `PK_SAFETY_BLOCK`.
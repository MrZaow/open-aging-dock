<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03242 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paliperidone -> 15-PGDH (`15pgdh_BROAD_03242`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral extended-release tablets `3–12 mg/day` once daily (`6 mg/day` initial/recommended for adults with schizophrenia or schizoaffective disorder; OpenFDA).
- **Bioavailability (%F) & PK**: Absolute oral bioavailability is **`28%`** (`Tmax ≈ 24 h`, `t1/2 ≈ 23 h`, steady state in `4–5 days`, mean steady-state peak:trough ratio `1.7` at `9 mg`; OpenFDA). High-fat meal increases mean `Cmax` by `+60%` and `AUC` by `+54%`. Apparent `Vd = 487 L`, `59%` excreted unchanged in urine (`80%` total radioactivity in urine, `11%` feces); renal impairment reduces clearance `32%–71%` (`1.5–4.8×` AUC increase; OpenFDA).
- **Plasma Protein Binding & Cmax**: Racemic plasma protein binding is **`74%`** (`fu = 0.26`, OpenFDA). Exact absolute oral ER `Cmax` (`ng/mL`) was not reported in the retrieved OpenFDA 12.3 excerpt or retrieved EuropePMC abstracts.
- **BBB / CNS Penetration**: Physicochemically CNS-active (`MW 426.49`, `ALogP 3.08`, `PSA 84.39 Å²`), though subject to **P-gp (`ABCB1`) efflux** (PMID:41582771, PMID:42654075). Older Alzheimer's patients exhibit heightened central `D2/3` sensitivity and mortality due to BBB breakdown (PMID:43065708).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1621`)**: Phase `4`, `oral=True`, **`black_box_warning=1`**, `withdrawn_flag=False`, first approved `2006`, `MW 426.49`, `ALogP 3.08`, `PSA 84.39`, `0` Ro5 violations, `QED 0.69`.
- **Targets vs. 15-PGDH**: Potent **5-HT2A** (`CHEMBL224`, `Ki = 0.83 nM`, `pChEMBL = 9.08`) and **D2 dopamine receptor** (`CHEMBL217`, `Ki = 1.6 nM`, `pChEMBL = 8.80`) antagonist, plus sub-10 nM activity at `α2C` (`2.7 nM`), `α2B` (`4.0 nM`), `5-HT7` (`6.8 nM`), `5-HT1D` (`7.3 nM`), and `D3` (`7.5 nM`). Zero experimental `15-PGDH` bioactivity in ChEMBL (`282` records) or EuropePMC; docking `-10.854 kcal/mol` (`STABLE_BINDER`, RMSD `1.227 Å`).
- **Safety Blockers**: **FDA Boxed Warning** for **increased mortality in elderly patients with dementia-related psychosis** (OpenFDA); cerebrovascular events/stroke, neuroleptic malignant syndrome, **QT prolongation** (PMID:42678219), **tardive dyskinesia** (PMID:42487657), **leukopenia/neutropenia** (PMID:42924238), extrapyramidal symptoms (PMID:39789472), hyperprolactinemia, orthostatic hypotension, and falls (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `217` total trials (`NCT00299715`, `NCT00330863`, `NCT00757705`), `8` in geriatric/elderly searches (`NCT00085748`, `NCT00752427`, `NCT02374567` terminated), all neuropsychiatric.
- **Conclusion**: FDA Boxed Warning for elderly mortality plus sub-2 nM D2/5-HT2A CNS blockade and QT/EPS/hematologic toxicities enforce `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Risperidone -> 15-PGDH (`15pgdh_BROAD_03765`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `1–16 mg/day` orally (`2–8 mg/day` adult schizophrenia target; `1–6 mg/day` bipolar mania; OpenFDA) or LAI `25–75 mg` IM q2w (`PMID:15246468`) / `75–100 mg` monthly (`PMID:40002797`) / subcutaneous `TV-46000` (`PMID:42295697`).
- **Bioavailability (%F) & Clearance**: Absolute oral **`%F = 70%`** (`CV 25%`, tablet relative `%F = 94%`; OpenFDA; `66%` parent / `100%` active moiety in `PMID:7690693`), `Tmax = 1 h`, `Vd = 1–2 L/kg`. Extensively metabolized by **CYP2D6** to active `9-hydroxyrisperidone` (paliperidone): parent `t1/2 = 3 h` (EM) to `20–22 h` (PM), active moiety `t1/2 ≈ 20 h` (OpenFDA, `PMID:7690693`, `PMID:7507814`).
- **Plasma Exposure & Protein Binding**: Dose-proportional PK across `1–16 mg/day`. In `37` patients (`4–8 mg/day`, `PMID:10639689`), median parent steady-state `C/D` ratio ranged from `0.6` (UM) and `1.1` (homozygous EM) to `17.4 nM/mg` (CYP2D6 PM), corresponding to **`~2.4–139 nM` total parent** depending on genotype; active-moiety LAI `75–100 mg` `Cmax = 55.7–59.0 ng/mL` (`~136–144 nM` at MW `410.49`, `PMID:40002797`). Plasma protein binding is **`~90%`** for risperidone (`fu ≈ 0.10`) and **`77%`** for 9-OH-risperidone (`fu = 0.23`; OpenFDA), giving single-digit-nM unbound parent in EMs.
- **BBB Penetration**: High CNS penetration (`ALogP 3.59`, `PSA 64.16 Å²`, `HBD 0`), achieving high striatal `D2`/`5-HT2A` receptor occupancy (`PMID:41595654`) with heightened antipsychotic CNS sensitivity in Alzheimer's BBB breakdown (`PMID:43065708`).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL85`)**: Phase `4`, `oral=true`, `parenteral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `1993`, `MW 410.49`, `ALogP 3.59`, `PSA 64.16`, `0` Ro5 violations, `QED 0.66`.
- **Targets vs. 15-PGDH**: Sub-nanomolar antagonist at **5-HT2A** (`Ki = 0.16 nM`, `pChEMBL = 9.80`), **D2** (`Ki = 0.44 nM`, `pChEMBL = 9.36`), and **α1-adrenergic** (`Ki = 0.69 nM`) receptors, plus **KCNH2 (`hERG`) `IC50 = 151.36–260 nM`** (`pChEMBL = 6.58–6.82`). Zero `15-PGDH` bioactivity in ChEMBL (`1,723` records); docking `-10.72 kcal/mol` (`STABLE_BINDER`, `RMSD 1.714 Å`).
- **Safety Blockers**: Carries an **FDA Boxed Warning for increased mortality in elderly patients with dementia-related psychosis**, plus warnings for **cerebrovascular events/stroke in elderly dementia patients**, **neuroleptic malignant syndrome**, **tardive dyskinesia**, metabolic dysregulation, orthostatic hypotension, and QTc prolongation (OpenFDA, `PMID:42640817`, `PMID:42192764`, `PMID:43108290`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `607` total trials (`64` in aging/dementia queries, e.g., `NCT00208819`, `NCT00182013`, `NCT02202213`), all psychiatric/agitation-focused; zero `15-PGDH` or longevity endpoints.
- **Conclusion**: FDA Boxed Warning for elderly mortality/stroke, sub-nanomolar D2/5-HT2A/α1 blockade, and `151 nM` hERG inhibition enforce `PK_SAFETY_BLOCK`.
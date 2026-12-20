<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL2106825 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Medrogestone -> 11β-HSD1 (`hsd11b1_CHEMBL2106825`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Oral Exposure, and BBB Profile
- **Regulatory & Clinical Status**: Legacy synthetic progestin (`CHEMBL2106825`, Phase `4` ex-US), **not FDA-approved in the US** (`OpenFDA` returned `404 Not Found`), with **`0` trials** on `ClinicalTrials.gov`.
- **PK Parameters (%F, Cmax, Protein Binding)**: Quantitative human oral `%F`, steady-state `Cmax` (`nM`/`ng/mL`), `t1/2`, and plasma protein binding `%` were **absent** in ChEMBL and all retrieved EuropePMC `SRC:MED` abstracts.
- **Physicochemistry & BBB**: Lipophilic steroid (`MW 340.51`, `ALogP 5.28` [1 Ro5 violation], `PSA 34.14 Å²`, `QED 0.65`) capable of passive CNS penetration, consistent with central progesterone-receptor-driven meningioma risk, though human CSF PK data are unavailable.

## 2. ChEMBL Properties, Target Gap, and Safety Blockers
- **ChEMBL (`CHEMBL2106825`)**: `oral=False` (unannotated route flag), `black_box_warning=0`, `withdrawn_flag=False`, `0` bioactivity records, `0` mechanisms, `0` ChEMBL drug warnings. Zero experimental `HSD11B1` activity; docking `-10.954 kcal/mol` (`STABLE_BINDER`, RMSD `1.915 Å`).
- **Safety Blockers (Causal CNS Tumor Risk)**:
  1. **Intracranial Meningioma (`PMID:38537944`, French National Health Data System `18,061` surgery cases vs `90,305` controls)**: Medrogestone significantly elevated intracranial meningioma risk (**`OR = 3.49`, 95% CI `2.38–5.10`**), driven by prolonged use (`≥1 year`).
  2. **Sphenoorbital Meningioma (`PMID:43104770`, `4,023` cases vs `40,230` controls)**: Medrogestone carried **`OR = 6.2` (`95% CI 2.7–14.1`)**.
  3. **FAERS Disproportionality (`PMID:40381587`)**: Medrogestone showed extreme meningioma reporting signal (**`ROR = 871.48`, 95% CI `256.38–2,962.25`**), and progestin-associated meningiomas require drug cessation to stabilize or regress (PMID:39802864, PMID:41732194).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Confirmed 3.5–6.2-fold intracranial/sphenoorbital meningioma risk in national cohorts, US non-approval, absent human PK quantification, and zero experimental `HSD11B1` potency mandate `PK_SAFETY_BLOCK`.
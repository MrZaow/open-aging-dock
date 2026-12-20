<!-- task_key=pk_cmax_audit:rock2_CHEMBL73383 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lodiperone -> ROCK2 (`rock2_CHEMBL73383`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status and Human PK Gaps
- **Clinical Development & Gaps**: Legacy unapproved Phase 2 antipsychotic/neuroleptic (`CHEMBL73383`, `max_phase=2.0`, OpenFDA not found, `CT.gov = 0`). Literature is restricted to its 1989 medicinal chemistry/preclinical neuroleptic report (`PMID:2571727`, `CHEMBL1124344`) and a quantum chemistry calculation (`PMID:33299000`).
- **Zero Human PK**: **Human clinical dose, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/BBB PK are completely unpublished.** Physicochemical properties (`MW 436.31`, `ALogP 4.45`, `PSA 52.48 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.64`) are consistent with passive CNS permeability.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL73383`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 436.31`, `ALogP 4.45`, `PSA 52.48`, `0` Ro5 violations, `QED 0.64`.
- **Targets vs. ROCK2**: Flagged `known_primary_target` **Dopamine receptor (`CHEMBL2093868`, `IC50 = 68.0 nM`, `pChEMBL = 7.17`, rat)**. Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-9.975 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Preclinical data (`PMID:2571727`, `CHEMBL1124344`) establish potent central **dopaminergic neuroleptic activity** in mice, rats, and dogs (`ED50 = 0.21–2.7 mg/kg`; mouse `LD50 = 2,000 mg/kg`). Chronic dopamine-receptor antagonism in aging populations carries severe CNS sedation, extrapyramidal, orthostatic, metabolic, and elderly mortality class risks, with zero clinical PK or safety characterization in humans.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` studies.
- **Conclusion**: Central `68 nM` dopamine-receptor neuroleptic pharmacology combined with absent human PK/clinical safety data triggers `PK_SAFETY_BLOCK`.
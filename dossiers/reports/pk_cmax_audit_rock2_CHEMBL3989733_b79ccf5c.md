<!-- task_key=pk_cmax_audit:rock2_CHEMBL3989733 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Omiloxetine -> ROCK2 (`rock2_CHEMBL3989733`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `OMILOXETINE` (`CHEMBL3989733`, PubChem CID `9981949`, CAS `176894-09-0`, UNII `H8YI0SSF7B`) is an unapproved legacy piperidine-based selective serotonin reuptake inhibitor (SSRI) analog annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL with `0` `drug_indication` or `mechanism` annotations.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches for `OMILOXETINE` and `H8YI0SSF7B` returned **`0` studies** (`0` aging trials).
- **EuropePMC & PK Gaps**: EuropePMC searches across `OMILOXETINE`, `Omiloxetina`, `H8YI0SSF7B`, and CAS `176894-09-0` returned **zero compound-specific human clinical or pharmacokinetic studies** (only generic Cochrane SSRI premature-ejaculation reviews such as `PMID:33745183` and a 2002 chemical process patent mentioning paroxetine/omiloxetine intermediates). Consequently, **human clinical dose, `%F`, total and unbound `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are completely unpublished**.
- **Physicochemical Profile**: `MW = 465.50`, **`ALogP = 5.06`** (`1` Ro5 violation), `PSA = 48.00 Å²`, `HBD = 0`, `HBA = 5`, `QED = 0.46`.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3989733`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, and **`0` experimental bioactivity records** (`0` `ROCK2` potency, `0` `hERG` data; docking `-10.633 kcal/mol`, `md_verdict: null`).
- **Safety Gaps**: No compound-specific human safety or QT data exist in any queried public API.

## 3. Audit Conclusion
- With zero OpenFDA records, zero ClinicalTrials.gov trials, zero published human dosing or `Cmax`/`%F`/`fu` PK data, and zero verified ROCK2 potency, clinical ROCK2 exposure cannot be substantiated (`PK_LOW_EXPOSURE`).
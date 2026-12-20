<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104113 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cinuperone -> ROCK2 (`rock2_CHEMBL2104113`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Status**: Unapproved, dormant experimental antipsychotic (`ChEMBL max_phase = 2.0`, `oral=false`, `parenteral=false`, `first_approval=None`; `OpenFDA` not found; `ClinicalTrials.gov` `0` studies).
- **Human PK Gaps**: EuropePMC returns only `6` general hits—none reporting human clinical dosing or PK (`PMID:7800667` rodent sigma/D2 binding comparison; `PMID:9435153` pigeon discrimination; `PMID:30881092`, `PMID:29920656`, `PMID:35709149` class antipsychotic reviews). Human dose, `%F`, total and unbound `Cmax`, `t1/2`, and `fu` are completely unpublished.
- **BBB Penetration**: Lipophilic, low-PSA tertiary amine (`MW 377.46`, `ALogP 4.16`, `PSA 36.44 Å²`, `HBD 0`, `0` Ro5 violations, `QED 0.60`), characteristic of CNS-penetrant butyrophenones, though human brain/CSF PK is unmeasured.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104113`)**: `black_box_warning=0`, `withdrawn_flag=false`, **`1` structural alert (`Ketone [MLSMR]`)**.
- **Targets vs. ROCK2**: **`0` ChEMBL bioactivity records** (`0` `ROCK2`, `0` `hERG`), `0` annotated mechanisms, and `0` indications. Literature (`PMID:7800667`, `PMID:9435153`) classifies cinuperone as a putative sigma/D2-related antipsychotic of the 4'-fluorobutyrophenone class.
- **Safety Blockers**: The 4-fluorophenyl-4-oxobutyl piperazine butyrophenone pharmacophore (`ALogP 4.16`, `PSA 36.44 Å²`, basic piperazine) carries severe class liabilities: hERG/QTc prolongation, extrapyramidal symptoms, tardive dyskinesia, sedation, and elevated mortality in older adults, with zero human PK/safety data.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` total trials, `0` aging trials.
- **Conclusion**: Abandoned `oral=false` butyrophenone neuroleptic with zero human PK, zero ChEMBL pharmacology, `Ketone` alert, and class CNS/cardiac risks warrants `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:rock2_CHEMBL2110736 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Duoperone (`AHR-6646`) -> ROCK2 (`rock2_CHEMBL2110736`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical Development**: Legacy discontinued Phase 2 trifluoromethyl-phenothiazine neuroleptic (`AHR-6646`, `CHEMBL2110736`, `max_phase=2.0`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials** across `DUOPERONE` and `AHR-6646`).
- **Human PK Gaps**: Only `3` records exist in EuropePMC (`2018` delirium review `PMID:29920656`, `1987` plasma HPLC analytical method `PMID:2889745` with no abstract/PK metrics, and `1979` preclinical pharmacology `PMID:45570`). **Zero quantitative human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF concentrations** are available.
- **Severe Physicochemical Liabilities**: Violates two Lipinski rules—**`MW 514.59`**, **`ALogP = 7.43`** (`XLogP = 7.2`), `PSA = 23.55 Å²`, `HBD = 0`, **`2` Ro5 violations**, **`QED = 0.25`**—predicting very poor aqueous solubility, high nonspecific plasma/tissue sequestration, and passive BBB accumulation.

## 2. ChEMBL Properties, Neuroleptic Pharmacology, and Safety Blockers
- **ChEMBL (`CHEMBL2110736`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`. **Zero ChEMBL bioactivity, mechanism, or ROCK2 records** exist (docking `-10.517 kcal/mol`, `md_verdict: null`).
- **Safety Blockers (`PMID:45570`, `PMID:29920656`)**: In `PMID:45570`, `AHR-6646` behaved as an ultra-long-acting central neuroleptic—blocking *d*-amphetamine lethality in mice for **1 hour to 7 days** post-dose, suppressing conditioned avoidance, inducing **prolonged catalepsy in rats** longer than chlorpromazine, and suppressing caudate-lesion apomorphine circling. Typical phenothiazine-butyrophenone hybrids carry severe extrapyramidal/cataleptic toxicity, tardive dyskinesia, sedation, anticholinergic/orthostatic hypotension, and QTc/hERG arrhythmia risks incompatible with chronic geroprotection.

## 3. Audit Conclusion
- Long-acting CNS cataleptic neuroleptic pharmacology, `ALogP 7.43` (`2` Ro5 violations, `QED 0.25`), discontinued legacy status, and zero human PK enforce `PK_SAFETY_BLOCK`.
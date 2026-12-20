<!-- task_key=pk_cmax_audit:rock2_CHEMBL2105804 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Implitapide (`BAY-13-9952`) -> ROCK2 (`rock2_CHEMBL2105804`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Development, Physicochemical Liabilities, and Human PK Gaps
- **Clinical Development**: Discontinued oral **microsomal triglyceride transfer protein (`MTP`, `CHEMBL2364681`) inhibitor** (`BAY-13-9952`, `CHEMBL2105804`, `max_phase=2.0`; OpenFDA returned not found). All **`3` registered Phase II lipid-lowering trials** (`NCT00079859` HeFH `n=120`; `NCT00079846` HoFH `n=60`; `NCT00080132` HTG `n=50`) were **`TERMINATED`** without posted results.
- **Human PK & Physicochemical Profile**: **Zero quantitative human plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** values were retrieved in EuropePMC or ClinicalTrials.gov. Violates two Lipinski rules—**`MW 531.70`**, **`ALogP = 6.98`** (`XLogP = 7.3`), `PSA = 67.15 Å²`, `HBD = 2`, **`2` Ro5 violations**, **`QED = 0.23`**—predicting poor aqueous solubility and extensive hepatic/lipoprotein partitioning.

## 2. ChEMBL Properties, Potency, and Hepatotoxicity Class Blocker
- **ChEMBL (`CHEMBL2105804`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `1` mechanism (`MTP inhibitor`), `0` bioactivity records (`0` ROCK2 activity; docking `-10.137 kcal/mol`, `md_verdict: null`).
- **Safety Blockers (MTP Hepatic Steatosis & Transaminitis)**: First-generation systemic MTP inhibitors that block hepatic VLDL/ApoB assembly consistently **elevate liver transaminases (ALT/AST) and induce hepatic steatosis / lipid retention in animals and humans** (`PMID:21406547`, `PMID:38325741`), along with GI malabsorption/steatorrhea—the exact dose-limiting hepatotoxicity that halted systemic MTP inhibitors such as BAY-13-9952 and prompted development of enterocyte-restricted analogs.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` terminated Phase II trials (`NCT00079859`, `NCT00079846`, `NCT00080132`), `0` aging trials.
- **Conclusion**: Systemic MTP hepatic steatosis/transaminitis class toxicity, termination of all `3` Phase II trials, `ALogP 6.98` (`QED 0.23`), and zero human PK or ROCK2 potency enforce `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:rock2_CHEMBL267932 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Mespiperone (`N-methylspiroperidol`) -> ROCK2 (`rock2_CHEMBL267932`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, PET Radioligand Use, and Human PK Gaps
- **Regulatory & Clinical Status**: `MESPIPERONE` (`3-N-methylspiperone`, `N-methylspiroperidol`, `CHEMBL267932`, PubChem CID `119146`, CAS `87539-19-3`) is an unapproved legacy butyrophenone (`max_phase=2.0`, `oral=false`, `parenteral=false`, `first_approval=None`; OpenFDA `not_found_or_404`; ClinicalTrials.gov `0` trials).
- **Human Exposure & BBB Penetration**: In EuropePMC, human use is restricted to **intravenous PET neuroimaging microdoses** of radiolabeled `[11C]`/`[18F]N-methylspiperone` (`PMID:8797238`, `PMID:7709339`, `PMID:28083689`, `PMID:2343913`, `PMID:1604422`), demonstrating high human BBB penetration and specific striatal/extrastriatal `D2` and cortical `5-HT2` receptor binding (`MW = 409.51`, `ALogP = 3.56`, `PSA = 43.86 Å²`, `HBD = 0`, `0` Ro5 violations, `QED = 0.68`). **No oral dosing, `%F`, therapeutic total/unbound `Cmax`, `fu`, or chronic human PK data exist**.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL267932`)**: `black_box_warning=0`, `withdrawn_flag=false`, `49` bioactivity records.
- **Picomolar Monoamine Off-Targets vs. ROCK2**:
  - **Dopamine D2 receptor (`CHEMBL217`, human): `Kd = 0.07 nM` (`pChEMBL = 10.15`), `Ki = 0.133 nM`** (`rat Kd = 0.097 nM`, `IC50 = 0.23 nM`).
  - **Dopamine D3 (`CHEMBL234`): `Ki = 0.265 nM`**; **Dopamine D4 (`CHEMBL219`): `Kd = 0.48 nM`**.
  - **Serotonin 5-HT2A (`CHEMBL322`, rat): `Ki = 0.5 nM`** (`pChEMBL = 9.30`).
  - Zero experimental `ROCK2` or `hERG` bioactivity in ChEMBL (docking `-9.905 kcal/mol`).
- **Safety Blockers**: Picomolar (`0.07 nM`) dopamine `D2` and `0.5 nM` `5-HT2A` antagonism by a `4'-fluorobutyrophenone` spiperone derivative carries severe neuroleptic class liabilities—acute extrapyramidal symptoms, tardive dyskinesia, neuroleptic malignant syndrome, QTc prolongation, and elevated mortality in older adults—alongside total absence of therapeutic human PK.

## 3. Audit Conclusion
- Complete lack of oral/therapeutic human PK (`Cmax`/`%F`/`fu`), PET-tracer-only human history, and picomolar `0.07 nM` `D2`/`D3`/`D4`/`5-HT2A` neuroleptic pharmacology mandate `PK_SAFETY_BLOCK`.
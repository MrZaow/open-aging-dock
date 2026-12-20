<!-- task_key=pk_cmax_audit:rock2_CHEMBL151475 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Abaperidone (`FI-8602`) -> ROCK2 (`rock2_CHEMBL151475`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Dosing, and Human PK Gaps
- **Clinical Development**: Legacy discontinued Phase 2 atypical antipsychotic (`FI-8602`, `CHEMBL151475`, `max_phase=2.0`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials** across `ABAPERIDONE` and `FI-8602`).
- **Preclinical Oral Activity & Missing Human PK**: Preclinical pharmacology (`PMID:9876110`) reported oral activity in mice (`ED50 = 0.24 mg/kg` PO in apomorphine-induced climbing) and rat catalepsy (`ED50 = 8.48 mg/kg` PO). However, **zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF/BBB PK** were retrieved across EuropePMC (`8` total hits, none clinical PK). Physicochemical properties (`MW 452.48`, `ALogP 4.21`, `PSA 88.94 Å²`, `HBD 1`) are compatible with CNS entry.

## 2. ChEMBL Properties, Off-Target Potency, and Safety Blockers
- **ChEMBL (`CHEMBL151475`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 452.48`, `ALogP 4.21`, `PSA 88.94`, `0` Ro5 violations, `QED 0.42`.
- **Targets vs. ROCK2**: Zero experimental `ROCK2` bioactivity in ChEMBL (`19` total records; docking `-10.075 kcal/mol`, `md_verdict: null`). Displays low-nanomolar CNS/vascular monoamine blockade:
  - **5-HT2A** (`CHEMBL322`): **`Ki = 1.9 nM`**, `IC50 = 6.2 nM` (`pChEMBL = 8.72`).
  - **α1A-adrenergic** (`CHEMBL319`): **`Ki = 2.4 nM`** (`pChEMBL = 8.62`).
  - **Dopamine D3** (`CHEMBL234`, human): **`Ki = 5.4 nM`** (`pChEMBL = 8.27`).
  - **Dopamine D2** (`CHEMBL339`): **`Ki = 12.0 nM`**, `IC50 = 17.0 nM` (`pChEMBL = 7.92`).
  - **5-HT1A** (`CHEMBL273`): `Ki = 94.0 nM`; **α2-adrenergic** (`CHEMBL2093864`): `Ki = 169.0 nM`; **D4** (`CHEMBL219`, human): `Ki = 179.0 nM`.
- **Safety Blockers**: Low-nanomolar `α1A` (`2.4 nM`), `D2/D3` (`5.4–12 nM`), and `5-HT2A` (`1.9 nM`) antagonism causes orthostatic hypotension, sedation, extrapyramidal symptoms/catalepsy, and hyperprolactinemia (`PMID:9876110`, `PMID:29920656`), while benzisoxazole/chromenone antipsychotics carry elderly dementia mortality and metabolic risks.

## 3. Audit Conclusion
- Discontinued Phase 2 antipsychotic with `1.9–12 nM` 5-HT2A/α1A/D3/D2 off-target blockade, zero human PK, and zero ROCK2 activity (`PK_SAFETY_BLOCK`).
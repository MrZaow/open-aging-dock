<!-- task_key=pk_cmax_audit:rock2_CHEMBL2106948 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Mespiperone C 11 (`[11C]N-methylspiperone`) -> ROCK2 (`rock2_CHEMBL2106948`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Modality & Regimen**: `CHEMBL2106948` (`[11CH3]N1CN(...)`) is **`[11C]N-methylspiperone`**, a short-lived carbon-11 positron emission tomography (PET) radioligand administered solely via intravenous tracer bolus injection for human brain imaging (`PMID:7909948`, `PMID:7480390`, `PMID:10647606`, `PMID:18686022`; `OpenFDA` not found; `ClinicalTrials.gov` `0` studies).
- **Human PK & Exposure**: No oral formulation or chronic therapeutic dosing regimen exists (`ChEMBL oral=false`, `parenteral=false`, `max_phase=2.0`). Quantitative therapeutic `%F`, steady-state `Cmax` (`ng/mL`), `t1/2`, and `fu` are unavailable because PET radiotracers are injected at sub-pharmacologic microdoses (`80 min` static scans in `PMID:18686022`).
- **BBB Penetration**: Readily crosses the human BBB to bind striatal dopamine D2 and cortical 5-HT2 receptors (`PMID:7909948`, `PMID:3821368`), exhibiting irreversible striatal trapping kinetics (`PMID:10647606`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2106948`)**: `MW 409.51`, `ALogP 3.56`, `PSA 43.86 Å²`, `HBA 4`, `HBD 0`, `0` Ro5 violations, `QED 0.68`, **`1` structural alert (`Ketone [MLSMR]`)**.
- **Targets vs. ROCK2**: **`0` ChEMBL bioactivity records** (`0` `ROCK2`, `0` `hERG`), `0` annotated mechanisms, and `0` indications. Non-radioactive butyrophenone N-methylspiperone acts as a high-affinity D2/5-HT2 antagonist (`PMID:3821368`: `20%` striatal and `91%` cortical binding blocked by ketanserin).
- **Safety**: Beyond microdose PET radiation constraints, pharmacologic-dose butyrophenone exposure would incur severe D2/5-HT2 neuroleptic, extrapyramidal, and QTc liabilities.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered CTGov trials, `0` aging trials.
- **Conclusion**: IV microdose `[11C]` PET radiotracer kinetics and total absence of chronic human therapeutic PK or ROCK2 potency dictate `PK_LOW_EXPOSURE`.
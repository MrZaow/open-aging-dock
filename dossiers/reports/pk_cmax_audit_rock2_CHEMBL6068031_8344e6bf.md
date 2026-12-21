<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068031 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Riselcaftor -> ROCK2 (`rock2_CHEMBL6068031`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory, Dosing, and Human Pharmacokinetics
- **Database & Trial Coverage**: Annotated as `max_phase=2.0` (`oral=False`) in ChEMBL (`CHEMBL6068031`; PubChem `CID:164571563`), but returns **0 OpenFDA labels (`404`)**, **0 ClinicalTrials.gov records**, and **0 EuropePMC publications** under `riselcaftor` or `DB21685`.
- **Human Dose, %F, Cmax & BBB**: No human clinical dose, oral bioavailability (`%F`), plasma `Cmax`, protein binding (`fu`), `t1/2`, or CSF/BBB PK metrics are available in any queried public API. Physicochemical properties (`MW 516.62`, `ALogP 4.76`, `PSA 94.59 Å²`) show `1` Ro5 violation (`MW > 500`) and borderline/restricted CNS permeability.

## 2. ChEMBL Properties, Potency, and Safety Context
- **ChEMBL (`CHEMBL6068031`)**: `MW 516.62`, `ALogP 4.76`, `PSA 94.59`, `HBA 6`, `HBD 1`, `1` Ro5 violation, `QED 0.40`.
- **Primary Target vs. ROCK2**: Potent **Cystic fibrosis transmembrane conductance regulator (`CFTR`, `CHEMBL4051`)** modulator (`EC50 = 10.0 nM`, pChEMBL `8.00`). Zero experimental `ROCK2` bioactivity in ChEMBL (`total_acts=1`); docking `-10.117 kcal/mol`.
- **Safety**: No compound-specific human safety or AE datasets are published in EuropePMC, OpenFDA, or ClinicalTrials.gov.

## 3. Audit Rationale
- **Conclusion**: Total absence of human dosing, `%F`, `Cmax`, `fu`, and trial evidence—alongside `10 nM` CFTR primary activity and unvalidated ROCK2 docking—mandates `PK_LOW_EXPOSURE`.
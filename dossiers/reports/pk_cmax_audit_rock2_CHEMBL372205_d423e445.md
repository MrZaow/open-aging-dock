<!-- task_key=pk_cmax_audit:rock2_CHEMBL372205 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lecozotan -> ROCK2 (`rock2_CHEMBL372205`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Human PK, and BBB / PET Occupancy
- **Clinical Development & Dosing**: Unapproved investigational Phase 2/3 Alzheimer's disease candidate (`SRA-333`, `CHEMBL372205`, `max_phase=3.0`, OpenFDA not found). Evaluated orally at `2, 5, 10 mg` single doses and `0.1–5 mg q12h` for 14 days in young and elderly healthy subjects (`PMID:19523013`), and `2, 5, 10 mg` sustained-release (SR) in Phase 2/3 AD (`NCT00277810`, `n=250`; `NCT00151333`).
- **Human PK & Protein Binding**: `PMID:19523013` reports rapid absorption, dose-proportional PK, extensive distribution, and rapid elimination, with `CL/F` ~`35%` lower in elderly subjects. ChEMBL in vitro ADMET (`CHEMBL3301361`) lists plasma protein binding of `82.05%–86.05%` (with one `99.1%` record) and BSEP `IC50 < 10,000 nM`. Numerical human plasma `Cmax`, absolute `%F`, and `t1/2` were not printed in the retrieved abstracts.
- **BBB Penetration**: Confirmed in human `[11C]WAY-100635` brain PET (`PMID:17507923`): single oral `5 mg` lecozotan achieved `44%` (young), `63%` (elderly), and `55%` (AD) peak `5-HT1A` receptor occupancy at `1 h` (`~70%` predicted steady-state peak RO at `5 mg q12h`).

## 2. ChEMBL Properties, Potency, and Tolerability Ceiling
- **ChEMBL (`CHEMBL372205`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 483.57`, `ALogP 3.58`, `PSA 81.93 Å²`, `HBD 0`, `0` Ro5 violations, `QED 0.53`.
- **Primary Target vs. ROCK2**: Potent silent **`5-HT1A` receptor (`CHEMBL214`) antagonist (`Ki = 1.6 nM`, `pChEMBL = 8.80`; `IC50 = 25–42 nM`)**. Zero experimental `ROCK2` bioactivity in ChEMBL (`11` records); docking `-9.947 kcal/mol` (`md_verdict: null`).
- **Exposure Ceiling & Safety**: In Phase I (`PMID:19523013`), single-dose MTD was `10 mg` and multiple-dose MTD was `>10 mg` (`5 mg q12h`), limited by transient **paraesthesia, dizziness, and visual disturbances peaking at `Tmax`**. Co-administration with citalopram `40 mg` (`NCT00538889`, `n=43`, `PMID:21733663`) caused mild serotonin toxicity in `1` subject at `Tmax`. Because `5 mg` already produces `55–63%` brain occupancy of a `1.6 nM` receptor and `10 mg` hits the CNS DLT ceiling, free exposure is restricted to single-digit nanomolar concentrations.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `8` total Alzheimer's/PK trials (`NCT00277810`, `NCT00151333`, `NCT00151398`, `NCT00366483`, `NCT00563732`, `NCT00538889`), all completed without regulatory approval; zero ROCK2 endpoints.
- **Conclusion**: Unquantified human `Cmax`/`%F`, a `5 mg q12h` tolerability ceiling driven by `1.6 nM` `5-HT1A` CNS engagement, and zero `ROCK2` potency establish `PK_LOW_EXPOSURE`.
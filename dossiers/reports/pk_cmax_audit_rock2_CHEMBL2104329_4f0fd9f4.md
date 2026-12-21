<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104329 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Idenast -> ROCK2 (`rock2_CHEMBL2104329`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `IDENAST` (`CHEMBL2104329`, PubChem CID `3038461`, CAS `108674-88-0`, UNII `ABY1GJ356X`, `NS00124464`) is an unapproved legacy indazolone-piperazine compound annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL with `0` `drug_indication` or `mechanism` entries.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches for `IDENAST` and all PubChem synonyms returned **`0` studies** (`0` aging trials).
- **EuropePMC & PK Gaps**: EuropePMC queries across `IDENAST`, `idenastum`, `ABY1GJ356X`, `NS00124464`, and CAS `108674-88-0` returned **`0` publications**. Therefore, **human clinical dose, `%F`, total and unbound `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are completely unpublished**.
- **Physicochemical Profile**: `MW = 474.58`, `ALogP = 4.54`, `PSA = 42.64 Å²`, `HBD = 0`, `HBA = 6`, `0` Ro5 violations, and `QED = 0.35`.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104329`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, and **`0` experimental bioactivity records** (`0` `ROCK2` potency, `0` `hERG` data; docking `-10.069 kcal/mol`, `md_verdict: null`).
- **Safety Gaps**: No human safety, tolerability, or cardiovascular/QT data exist in any queried API.

## 3. Audit Conclusion
- With zero OpenFDA records, zero CT.gov trials, zero EuropePMC PK/clinical literature, and zero verified ROCK2 bioactivity, human exposure cannot be established (`PK_LOW_EXPOSURE`).
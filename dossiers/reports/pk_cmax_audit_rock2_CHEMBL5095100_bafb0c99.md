<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095100 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Fulimetibant -> ROCK2 (`rock2_CHEMBL5095100`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `FULIMETIBANT` (`CHEMBL5095100`, PubChem CID `135150671`, CAS `2231142-90-6`, UNII `Z93D4NV99S`, `NCI-C190503`) is an unapproved investigational small molecule annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL with `0` `drug_indication` or `mechanism` annotations.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov searches for `FULIMETIBANT` and all PubChem synonyms/identifiers returned **`0` studies** (`0` aging trials).
- **EuropePMC & PK Gaps**: EuropePMC queries across `FULIMETIBANT`, `Z93D4NV99S`, `NCI-C190503`, and CAS `2231142-90-6` returned **`0` publications**. Consequently, **human clinical dose, route, `%F`, total and unbound `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are completely uncharacterized**.
- **Physicochemical Profile**: Carboxylic acid derivative with `MW = 487.45`, high lipophilicity **`ALogP = 5.80`** (`1` Ro5 violation), `PSA = 84.22 Å²`, `HBD = 2`, `HBA = 4`, and `QED = 0.43`, suggesting high plasma protein binding and limited passive BBB entry.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5095100`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, and **`0` experimental bioactivity records** (`0` `ROCK2` potency, `0` `hERG` data; docking `-10.159 kcal/mol`, `md_verdict: null`).
- **Safety Gaps**: Zero human safety or tolerability data exist in any queried public API.

## 3. Audit Conclusion
- Complete absence of clinical trials, published human dosing, `%F`, `Cmax`, `fu`, and experimental ROCK2 bioactivity dictates `PK_LOW_EXPOSURE`.
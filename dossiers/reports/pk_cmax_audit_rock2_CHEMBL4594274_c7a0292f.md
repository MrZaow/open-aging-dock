<!-- task_key=pk_cmax_audit:rock2_CHEMBL4594274 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Posenacaftor (PTI-801) -> ROCK2 (`rock2_CHEMBL4594274`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Clinical Trials, and Human PK Gaps
- **Clinical Dosing & Trials**: Investigational oral `p.Phe508del-CFTR` corrector (`PTI-801`, sharing binding mode with VX-445/elexacaftor in `PMID:38336013`; OpenFDA `not_found_or_404`) evaluated in **`4` completed cystic fibrosis Phase 1/2 trials**: `NCT03140527` (HV SAD/MAD/food/DDI & CF PK), `NCT03251092`, `NCT03500263` (triple combo with PTI-808/PTI-428), and `NCT06468527` (8-week triple `Diponecaftor` containing **posenacaftor `600 mg/day`**, dirocaftor `300 mg/day`, nesolicaftor `10 mg/day`). *(Note: `NCT00734461` is an unrelated Pain Therapeutics oxycodone/naltrexone code collision).*
- **Unpublished Human PK Parameters**: **All `4` CF trials have `hasResults=False`** on ClinicalTrials.gov, and EuropePMC queries (`posenacaftor`, `PTI-801`, `diponecaftor`) returned **zero quantitative human `Cmax`, `AUC`, `%F`, `t1/2`, or plasma protein binding (`fu`)** values.
- **Physicochemical & BBB Limits**: Quinoline-carboxylic acid with `MW = 445.52`, extreme lipophilicity **`ALogP = 6.16`** (`1` Ro5 violation), `PSA = 81.79 Å²`, `HBD = 1`, `HBA = 5`, and `QED = 0.40`, predicting poor aqueous solubility, very high plasma protein binding (low `fu`), and restricted unbound CNS penetration; no human CSF data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4594274`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, and **`0` experimental bioactivity records** (`0` `ROCK2` potency, `0` `hERG` data; docking `-9.872 kcal/mol`, `md_verdict: null`).
- **Safety Profile**: Compound-specific human AE tables from `NCT03140527`/`NCT06468527` are unpublished; CFTR modulator class reviews (`PMID:42654157`) note headache, hepatotoxicity, hypertension, and depression risks.

## 3. Audit Conclusion
- Complete absence of published human `Cmax`, `%F`, `t1/2`, `fu`, and CSF PK—paired with `ALogP 6.16` and zero verified ROCK2 potency—yields `PK_LOW_EXPOSURE`.
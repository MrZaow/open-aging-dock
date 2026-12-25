<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL95326 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL95326` (`CHEMBL95326`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL95326`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 3` records.
- **Registry Checks:** PubChem `CID 44329379` (`3` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL95326"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 386.46 Da`, `ALogP = 5.22`, `TPSA = 15.27 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 0`, `FormalCharge = 0`, `Ro5 violations = 1`, `QED = 0.6675`.
- **InChIKey:** `BPQWQDMGVXZBGU-YYWHXJBOSA-N` | **Consensus Docking:** `-9.787 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `0`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human glioblastoma T98G** (`CHEMBL614775`): **`LC50 = 13000.0 nM`** (`13 uM`, PubChem `AID 208710`).
- **Human medulloblastoma D283 Med** (`CHEMBL614476`): **`LC50 = 17000.0 nM`** (`17 uM`, PubChem `AID 55445`).
- **Human glioblastoma A172** (`CHEMBL614512`): **`LC50 = 20000.0 nM`** (`20 uM`, PubChem `AID 9801`).
- All 3 records from doc `CHEMBL1131267` (`PMID:9873641`, 1998): octahydrobenzo[g]quinolino[2,3-a]quinolidines synthesized for cytotoxic activity against human brain tumor cell lines.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: direct human cellular cytotoxicity (`LC50 = 13–20 uM` across three human CNS tumor lines, `PMID:9873641`) combined with high lipophilicity (`ALogP = 5.22`, `1` Ro5 violation) and ultra-low polarity (`TPSA = 15.27 A^2`, `0` rotatable bonds) predicting CNS accumulation and hERG/cytotoxicity liability; `0` human PK.

<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28267 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL28267` (`CHEMBL28267`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL28267`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 3` records.
- **Registry Checks:** PubChem `CID 10044292` (`4` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL28267"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 364.33 Da`, `ALogP = 2.16`, `TPSA = 61.82 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 2`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7002`.
- **InChIKey:** `HLLDMHFNBJJFDH-BQYQJAHWSA-N` | **Consensus Docking:** `-9.779 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `MLSMR:Dye 25`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Adenosine A2 receptor** (Rattus norvegicus brain, `CHEMBL2094117`): **`Ki = 134.0 nM`** (`pChEMBL = 6.87`, PubChem `AID 33594` Active).
- **Adenosine receptor A1** (Rattus norvegicus brain, `CHEMBL318`): `Ki = 3330.0 nM` (`pChEMBL = 5.48`, `AID 32327` Active); `A1/A2 Ratio = 25.0` (`CHEMBL2094131`, `AID 231678`; all doc `CHEMBL1126680`, `PMID:8496902`).

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: potent sub-micromolar CNS purinergic off-target affinity (**Adenosine A2 `Ki = 134.0 nM`**, `PMID:8496902`) combined with a ChEMBL **`MLSMR:Dye 25`** alert on an 8-styrylxanthine scaffold prone to E/Z photoisomerization, with `0` human PK or `15-PGDH` selectivity data.

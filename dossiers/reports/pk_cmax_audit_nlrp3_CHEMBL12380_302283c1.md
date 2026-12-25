<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL12380 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL12380` (`CHEMBL12380`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL12380`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 7` records.
- **Registry Checks:** PubChem `CID 10873732` (`7` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL12380"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 433.49 Da`, `ALogP = 3.58`, `TPSA = 101.19 A^2`, `HBD = 1`, `HBA = 5`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6777`.
- **InChIKey:** `ANIOJWNZAZTXNL-UHFFFAOYSA-N` | **Consensus Docking:** `-9.782 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `MLSMR:Hetero_hetero`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Rattus norvegicus aortic rings** (`CHEMBL376`): **`EC50 = 263.03 nM`** (`pChEMBL = 6.58`, **`Emax = 84.0 %`**, PubChem `AID 197350`/`180022`).
- **Rattus norvegicus tracheal strips** (`CHEMBL376`): `EC50 = 1380.38 nM` (`pChEMBL = 5.86`, `Emax = 90.8 %`, `AID 197351`/`180023`; `Delta pEC50 = 0.72`).
- **Rat SUR2A / SUR2B (`ABCC9`, `CHEMBL3244`)**: `pKD = 5.5` (SUR2A, `AID 208988`) and **`pKD = 6.12`** (SUR2B, `~759 nM`, `AID 208992`; all doc `CHEMBL1135733`, `PMID:11855989`).

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: potent sub-micromolar functional vascular relaxation (**`EC50 = 263.03 nM`**, `Emax 84.0%`) and `SUR2B`/`SUR2A` (`ABCC9`) K(ATP)-channel opener pharmacology (`PMID:11855989`), posing severe hypotension and cardiovascular off-target risk with `0` human PK or NLRP3 selectivity data.

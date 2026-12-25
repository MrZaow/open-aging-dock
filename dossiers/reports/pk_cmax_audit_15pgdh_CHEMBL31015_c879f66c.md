<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL31015 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL31015` (`CHEMBL31015`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL31015`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 1` records.
- **Registry Checks:** PubChem `CID 44280287` (`1` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL31015"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 413.48 Da`, `ALogP = 3.5`, `TPSA = 89.54 A^2`, `HBD = 1`, `HBA = 6`, `RotB = 5`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6886`.
- **InChIKey:** `YJDORPMUYHJEBA-UHFFFAOYSA-N` | **Consensus Docking:** `-9.789 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = thioester` | ChEMBL alerts = `Dundee:thioester`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Mus musculus** (`CHEMBL375`, doc `CHEMBL1125159`, `PMID:2329563`): Blood glucose decrease in diabetic *db/db* mice scored unquantified/inactive in ChEMBL & PubChem (`1` assay row, `0` active).
- **Literature (`PMID:2329563`, 1990)**: 5-(Naphthalenylsulfonyl)-2,4-thiazolidinediones tested in *db/db* mice as antihyperglycemic agents; zero human PK or quantitative IC50 data.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: carries both **RDKit Brenk `thioester`** and **ChEMBL `Dundee:thioester`** reactive structural alerts on an electrophilic C5-naphthylsulfonyl-2,4-thiazolidinedione motif (ring-opening/hepatotoxic TZD liability) coupled with `0` human PK/safety data and `0` quantitative `15-PGDH` or `hERG` measurements.

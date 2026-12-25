<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL27073 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL27073` (`CHEMBL27073`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL27073`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 2` records.
- **Registry Checks:** PubChem `CID 10405292` (`2` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL27073"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 345.42 Da`, `ALogP = 3.31`, `TPSA = 75.44 A^2`, `HBD = 1`, `HBA = 5`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.785`.
- **InChIKey:** `ZMPJUCMGYZSVMK-UHFFFAOYSA-N` | **Consensus Docking:** `-9.776 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `MLSMR:Hetero_hetero`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Endothelin-1 receptor** (Rattus norvegicus thoracic aorta & VSM-A10, `CHEMBL4566`): **`IC50 = 840.0 nM`** (`pChEMBL = 6.08`, docs `CHEMBL1128243`/`CHEMBL1128709`, `PMID:7861414`, `PMID:7731020`; PubChem `AID 66057`/`66201` Active).
- **Literature (`PMID:7731020`, `PMID:7861414`, 1995)**: Potent functional sulfonamide ETA receptor antagonist series; zero human PK, hERG, or 15-PGDH selectivity data.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: confirmed sub-micromolar vascular off-target pharmacology (**Endothelin-1 receptor `IC50 = 840.0 nM`** in vascular smooth muscle cells, `PMID:7731020`/`PMID:7861414`) plus `MLSMR:Hetero_hetero`, with `0` human PK, `0` hERG safety data, and `0` `15-PGDH` selectivity data.

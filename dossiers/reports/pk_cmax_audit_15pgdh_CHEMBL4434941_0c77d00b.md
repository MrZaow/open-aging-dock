<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4434941 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL4434941` (`CHEMBL4434941`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL4434941`):** `max_phase = None`, `pref_name = None`, `molecule_type = Unknown`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 4` records.
- **Registry Checks:** PubChem `CID 155510663` (`4` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL4434941"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 392.43 Da`, `ALogP = 4.08`, `TPSA = 60.85 A^2`, `HBD = 1`, `HBA = 3`, `RotB = 5`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7118`.
- **InChIKey:** `YWAFKNHDMNEFPA-UHFFFAOYSA-N` | **Consensus Docking:** `-9.788 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `0`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human PDK3 (`CHEMBL3893`)**: **`IC50 = 142.0 nM`** (`pChEMBL = 6.85`, PubChem `AID 1604075` Active).
- **Human PDK4 (`CHEMBL4141`)**: **`IC50 = 390.0 nM`** (`pChEMBL = 6.41`, PubChem `AID 1604073` Active).
- **Human PDK2 (`CHEMBL3861`)**: `IC50 = 2040.0 nM` (`pChEMBL = 5.69`, PubChem `AID 1604072` Active).
- **Human PDK1 (`CHEMBL4766`)**: Unquantified/Inconclusive (`AID 1604074`; all doc `CHEMBL4402524`, `PMID:31469962`).

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: potent sub-micromolar inhibition of critical human mitochondrial metabolic regulators **PDK3 (`142.0 nM`)** and **PDK4 (`390.0 nM`)** (`PMID:31469962`) creates severe bioenergetic/metabolic off-target perturbation risk, with `0` human PK/safety data, `0` hERG profiling, and `0` `15-PGDH` selectivity.

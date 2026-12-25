<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL39033 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL39033` (`CHEMBL39033`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL39033`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 3` records.
- **Registry Checks:** PubChem `CID 21224938` (`3` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL39033"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 447.52 Da`, `ALogP = 3.34`, `TPSA = 86.79 A^2`, `HBD = 1`, `HBA = 4`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6646`.
- **InChIKey:** `OXCLENVMHHTHLI-UHFFFAOYSA-N` | **Consensus Docking:** `-9.786 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `MLSMR:Hetero_hetero`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human lung carcinoma A549** (`CHEMBL392`): **`IC50 = 440.0 nM`** (`pChEMBL = 6.36`, MTT assay, `AID 8666`).
- **Human ovarian adenocarcinoma SK-OV-3** (`CHEMBL614925`): **`IC50 = 560.0 nM`** (`pChEMBL = 6.25`, `AID 202502`).
- **Human leukemia K562** (`CHEMBL385`): `IC50 = 4120.0 nM` (`pChEMBL = 5.38`, `AID 94802`).
- All from doc `CHEMBL1131388` (`PMID:9873387`, 1998): antitumor 1-(1-benzoylindoline-5-sulfonyl)-4-phenyl-4,5-dihydroimidazolone series showing broad, potent cytotoxicities.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: potent sub-micromolar broad-spectrum human cytotoxicity (`A549 IC50 = 440.0 nM`, `SK-OV-3 IC50 = 560.0 nM`, `PMID:9873387`), plus `MLSMR:Hetero_hetero` alert, `0` human PK data, and `0` experimental NLRP3 activity.

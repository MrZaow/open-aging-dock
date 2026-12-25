<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL27187 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL27187` (`CHEMBL27187`)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL27187`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 2` records.
- **Registry Checks:** PubChem `CID 10067008` (`2` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL27187"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 359.41 Da`, `ALogP = 3.2`, `TPSA = 101.3 A^2`, `HBD = 2`, `HBA = 5`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7447`.
- **InChIKey:** `LLXDCSYQXGOAPS-UHFFFAOYSA-N` | **Consensus Docking:** `-9.801 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `MLSMR:Hetero_hetero`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Endothelin-1 receptor** (Rattus norvegicus VSM-A10 & thoracic aorta, `CHEMBL4566`): **`IC50 = 1300.0 nM`** (`pChEMBL = 5.89`, docs `CHEMBL1128709`/`CHEMBL1128243`, `PMID:7731020`, `PMID:7861414`; PubChem `AID 66057`/`66201`).
- **Literature (`PMID:7731020`, `PMID:7861414`, 1995)**: Sulfonamide ETA receptor antagonist QSAR/SAR series; no human PK, Ames, hERG, or 15-PGDH data reported.

## 4. Audit Verdict Rationale
Assigned `PK_LOW_EXPOSURE`: strictly preclinical (`max_phase = None`, `0` trials, `0` OpenFDA labels, `0` human `Cmax`/`fu`/`%F`). RDKit shows `0` Ro5 violations, `0` PAINS/Brenk alerts (`MLSMR:Hetero_hetero` only for isoxazole N-O), high `TPSA = 101.30 A^2` restricting passive permeability, and only micromolar (`>1 uM`) rat ET-1 binding (`1300.0 nM`) without potent (<1 uM) cytotoxic, off-target, or hERG alerts.

<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL117309 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL117309` (`CHEMBL117309`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL117309`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 1` records.
- **Registry Checks:** PubChem `CID 10948261` (`1` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL117309"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 356.33 Da`, `ALogP = 3.13`, `TPSA = 86.88 A^2`, `HBD = 3`, `HBA = 4`, `RotB = 2`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6159`.
- **InChIKey:** `ODHWLOJXFMYAOQ-UHFFFAOYSA-N` | **Consensus Docking:** `-9.785 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = phthalimide` | ChEMBL alerts = `Dundee:phthalimide`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human tyrosine-protein kinase Lck** (`CHEMBL258`, doc `CHEMBL1135526`, `PMID:12139450`): `IC50 = 11000.0 nM` (`pChEMBL = 4.96`, recombinant human p56 Lck; PubChem `AID 223964`).
- **Literature (`PMID:12139450`, 2002)**: ATP-competitive kinase-hinge inhibitor series targeting Lck/Hck; broader kinome selectivity, hERG, and human PK were never measured.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: triggers **RDKit Brenk `phthalimide`** and **ChEMBL `Dundee:phthalimide`** reactive/cyclic-imide structural alerts (hydrolytic/teratogenic imide liability) and carries an unprofiled ATP-competitive kinase-hinge scaffold (`Lck IC50 = 11000.0 nM`, `PMID:12139450`) with `0` human PK or safety data.

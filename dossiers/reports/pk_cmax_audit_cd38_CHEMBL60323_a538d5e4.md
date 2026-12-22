<!-- task_key=pk_cmax_audit:cd38_CHEMBL60323 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL60323

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `cd38` | **Molecule:** `CHEMBL60323` (CID 14969535)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL60323`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 2` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 364.45 Da | **ALogP:** 3.28 | **TPSA:** 49.85 A2
- **HBD / HBA / RotB:** 0 / 3 / 3
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.8398
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL60323 is a preclinical 1-(1-(4-methoxybenzoyl)piperidin-4-yl)-3,4-dihydroquinolin-2-one from an orally active vasopressin V1 antagonist series (PMID:8393113, doc CHEMBL1126733; PubChem CID 14969535). ChEMBL records 2 rat binding assays: Vasopressin V1a receptor IC50 = 620.0 nM (pChEMBL 6.21) and Vasopressin V2 receptor IC50 > 100000.0 nM. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), and EuropePMC = 0 hits for CHEMBL60323. There are 0 human PK, Cmax, fu, %F, CD38 enzymatic IC50, or hERG measurements.

### 4. Audit Verdict Rationale
Assigned PK_SAFETY_BLOCK due to confirmed sub-micromolar off-target pharmacology at mammalian Vasopressin V1a receptor (IC50 = 620.0 nM, pChEMBL 6.21), which regulates vascular tone, blood pressure, and platelet function, coupled with 0 human PK/safety data and unmeasured CD38 potency.

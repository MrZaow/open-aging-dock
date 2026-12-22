<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL57515 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL57515

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL57515` (CID 15052914)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL57515`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 3` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 348.19 Da | **ALogP:** 2.82 | **TPSA:** 67.75 A2
- **HBD / HBA / RotB:** 1 / 3 / 3
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7915
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL57515 (PubChem CID 15052914) is a preclinical 2-(substituted-phenyl)-1,2,4-triazine-3,5(2H,4H)-dione tested exclusively for avian anticoccidial activity (PMID:2061927, PMID:1635056, PMID:8411009). ChEMBL contains 3 entries: Eimeria tenella Log 1/MEC = 1.64, Gallus gallus Log 1/MEC = 1.64, and MEC = 8.0 p.p.m. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL57515. Zero mammalian bioactivities, zero cytotoxicity/hERG measurements, and zero human PK, Cmax, fu, %F, or 15-PGDH IC50 data exist.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, 0 RDKit PAINS/Brenk alerts, 0 Ro5 violations (QED 0.7915), and no mammalian cytotoxic, hERG, or off-target alerts in ChEMBL or literature.

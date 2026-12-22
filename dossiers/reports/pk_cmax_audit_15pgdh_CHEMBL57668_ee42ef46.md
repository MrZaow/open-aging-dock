<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL57668 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL57668

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Molecule:** `CHEMBL57668` (No PubChem CID returned by InChIKey)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL57668`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 3` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 304.44 Da | **ALogP:** 4.98 | **TPSA:** 27.82 A2
- **HBD / HBA / RotB:** 2 / 1 / 4
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.6984
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL57668 is a preclinical indolylcyclohexylamine from an SSRI antidepressant series (PMID:11459653, doc CHEMBL1134143). ChEMBL lists 3 off-target records: rat serotonin transporter (SERT) Ki = 107.0 nM (pChEMBL 6.97), rat alpha-1 adrenergic receptor = 64.0% inhibition (at 1 uM), and human 5-HT1A = 32.0% inhibition. Physicochemical profile shows very low TPSA (27.82 A2) and borderline lipophilicity (ALogP = 4.98) on a basic secondary amine, predicting high CNS penetration and hERG channel liability. ClinicalTrials.gov = 0, OpenFDA = 404, PubChem CID = none returned by InChIKey, 0 human PK/Cmax/fu/%F or 15-PGDH/hERG data.

### 4. Audit Verdict Rationale
Assigned PK_SAFETY_BLOCK due to potent 107.0 nM SERT off-target affinity and 64% alpha-1 adrenergic blockade (cardiovascular/orthostatic hypotension & serotonergic CNS risk amplified by TPSA 27.82 A2 and ALogP 4.98), with 0 human PK or 15-PGDH selectivity data.

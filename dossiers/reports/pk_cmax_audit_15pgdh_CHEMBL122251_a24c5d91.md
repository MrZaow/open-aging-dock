<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122251 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL122251

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL122251` (CID 3670955)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL122251`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 4` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 248.28 Da | **ALogP:** 3.78 | **TPSA:** 37.30 A2
- **HBD / HBA / RotB:** 1 / 2 / 2
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7007
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL122251 (PubChem CID 3670955; CAS 21009-99-4) is a preclinical (1-hydroxynaphthalen-2-yl)(phenyl)methanone tested in 1990 topical anti-inflammatory assays (PMID:2104936, doc CHEMBL1124955; also doc CHEMBL3044746). ChEMBL lists 4 weak measurements: rat 5-lipoxygenase IC50 = 20000.0 nM (pChEMBL 4.70, twice), bovine cyclooxygenase inhibition = 26.0%, and mouse arachidonic-acid ear edema inhibition = 30.0%. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL122251 or CAS 21009-99-4. Zero human PK, Cmax, fu, %F, 15-PGDH IC50, or hERG data.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, 0 RDKit PAINS/Brenk alerts, 0 Ro5 violations, and only weak >= 20 uM eicosanoid enzyme activity without potent off-target, cytotoxic, or hERG alerts.

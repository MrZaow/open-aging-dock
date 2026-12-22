<!-- task_key=pk_cmax_audit:cd38_CHEMBL37093 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL37093

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `cd38` | **Molecule:** `CHEMBL37093` (CID 14810882)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL37093`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 1` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 305.38 Da | **ALogP:** 3.70 | **TPSA:** 42.16 A2
- **HBD / HBA / RotB:** 0 / 4 / 2
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7238
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL37093 (PubChem CID 14810882) is a preclinical 3-(naphthalen-2-yl)-5-(quinuclidin-3-yl)-1,2,4-oxadiazole evaluated as a 5-HT3 receptor ligand (PMID:1992112, doc CHEMBL1125715). Its sole ChEMBL entry is rat 5-HT3 receptor binding IC50 = 1479.11 nM (pChEMBL 5.83). ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL37093. Zero human PK, Cmax, fu, %F, CD38 IC50, cytotoxicity, or hERG measurements exist.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, 0 RDKit PAINS/Brenk alerts, 0 Ro5 violations, and only micromolar (> 1 uM; 1479.11 nM) 5-HT3 off-target affinity without potent cytotoxic, hERG, or reactive alerts.

<!-- task_key=pk_cmax_audit:cd38_CHEMBL40936 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL40936

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `cd38` | **Molecule:** `CHEMBL40936` (CID 478759)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL40936`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 4` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 363.35 Da | **ALogP:** 3.19 | **TPSA:** 91.12 A2
- **HBD / HBA / RotB:** 1 / 4 / 3
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.6051
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL40936 is an early preclinical 3-quinolinecarboxamide derivative reported as an antiherpetic agent (PMID:8388470, doc CHEMBL1127020). ChEMBL records 4 preclinical entries: HSV-2 plaque-reduction MIC = 0.26 ug/mL, Vero cell maximum tolerated level (MTL) > 100.0 ug/mL, mouse oral minimum effective dose (MED) = 'Not active', and mouse oral maximum tolerated dose (MTD) > 200.0 mg/kg. No human clinical trials (ClinicalTrials.gov v2 = 0), no FDA drug labels (OpenFDA = 404), and no human plasma Cmax, unbound fraction (fu), half-life, or oral bioavailability (%F) values exist. Docking score on CD38 is -10.563 kcal/mol (consensus), with zero measured CD38 IC50 or hERG data.

### 4. Audit Verdict Rationale
Because there are 0 human PK/Cmax/fu/%F measurements and no potent mammalian cytotoxicity (Vero MTL > 100 ug/mL), no sub-micromolar off-target, no hERG data, and 0 PAINS/Brenk alerts, PK_LOW_EXPOSURE is assigned. Achieving free systemic Cmax relevant to CD38 inhibition remains unverified.

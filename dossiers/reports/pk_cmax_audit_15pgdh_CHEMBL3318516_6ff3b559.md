<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318516 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL3318516

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL3318516` (CID 118708965)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL3318516`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 1` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 346.45 Da | **ALogP:** 5.85 | **TPSA:** 37.30 A2
- **HBD / HBA / RotB:** 1 / 3 / 3
- **Lipinski Ro5 Violations:** 1 | **QED:** 0.6463
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL3318516 (PubChem CID 118708965) is a preclinical 3-hydroxy-2-(naphthalen-2-ylthio)-5-phenylcyclohex-2-en-1-one screened in a human LDHA inhibitor series (PMID:25037916, doc CHEMBL3352775), where it was inactive with human LDHA IC50 > 100000.0 nM. EuropePMC returns 1 record mentioning CHEMBL3318516 (PMID:36646658, LDHA virtual screening context), while ClinicalTrials.gov v2 = 0 studies and OpenFDA = 0 labels (404). It has 1 Lipinski Ro5 violation (ALogP = 5.85 > 5) and an acidic enolized 1,3-diketone carbon acid (anionic at pH 7.4). Zero human PK, Cmax, fu, %F, or hERG data exist.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, 1 Ro5 violation (ALogP 5.85), no potent off-target or cytotoxicity recorded (LDHA IC50 > 100 uM), and 0 RDKit PAINS/Brenk alerts.

<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106488 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL106488

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL106488` (CID 11731917)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL106488`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 2` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 391.52 Da | **ALogP:** 3.35 | **TPSA:** 52.65 A2
- **HBD / HBA / RotB:** 1 / 3 / 5
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.8504
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL106488 is a preclinical 6-(4-amino-1-piperidinyl)carbonyl-2(1H)-quinolinone analog evaluated in canine hindlimb/coronary vasodilation assays (PMID:12825942, doc CHEMBL1145834). ChEMBL contains 2 canine in vivo ratio measurements relative to nifedipine at 10-fold higher molar doses: femoral blood flow (FBF) Ratio = 0.19 (at 10 nmol vs nifedipine 1 nmol) and coronary blood flow (CBF) Ratio = 0.07 (at 100 nmol vs nifedipine 10 nmol). ClinicalTrials.gov v2 returned 0 studies, OpenFDA returned 0 labels (404), and EuropePMC returned 0 hits for CHEMBL106488. Zero human PK, Cmax, fu, %F, 15-PGDH IC50, Cav1.2, or hERG data are available.

### 4. Audit Verdict Rationale
With 0 human trials/PK/Cmax/fu/%F, clean RDKit properties (0 Ro5 violations, QED 0.8504, 0 PAINS/Brenk alerts), and only weak 10x-dose canine vasodilatory ratios without potent cytotoxicity/hERG/off-target IC50 alerts, PK_LOW_EXPOSURE is assigned.

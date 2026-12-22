<!-- task_key=pk_cmax_audit:cd38_CHEMBL126717 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL126717

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `cd38` | **Molecule:** `CHEMBL126717` (CID 44350931)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL126717`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 3` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 415.60 Da | **ALogP:** 4.08 | **TPSA:** 54.45 A2
- **HBD / HBA / RotB:** 0 / 3 / 3
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7474
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL126717 is a preclinical camphor-sulfonyl spiroindenepiperidine derivative synthesized in an orally active nonpeptide oxytocin antagonist series (PMID:1331449, doc CHEMBL1125325). ChEMBL lists 3 rat receptor binding activities: Oxytocin receptor (OTR) IC50 = 1100.0 nM (pChEMBL 5.96), Vasopressin V1 receptor IC50 = 7900.0 nM (pChEMBL 5.10), and Vasopressin V2 receptor IC50 > 10000.0 nM. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL126717, and PubChem CID 44350931 lists no clinical synonyms. Human Cmax, fu, %F, clearance, CD38 IC50, and hERG data are completely absent.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: no human PK/Cmax/fu/%F exists, RDKit shows 0 PAINS/Brenk alerts and 0 Ro5 violations, and known mammalian off-targets are weakly micromolar (>= 1100 nM) without potent sub-micromolar off-target, cytotoxic, or hERG alerts.

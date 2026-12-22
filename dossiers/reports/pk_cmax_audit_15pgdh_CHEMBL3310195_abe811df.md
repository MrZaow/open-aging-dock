<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310195 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL3310195

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL3310195` (CID 118706339)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL3310195`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 4` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 293.33 Da | **ALogP:** 2.16 | **TPSA:** 78.61 A2
- **HBD / HBA / RotB:** 2 / 3 / 1
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7213
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL3310195 (PubChem CID 118706339) is a preclinical 2-substituted-5,6,7,8-tetrahydronaphthalene derivative reported in PMID:24657569 (doc CHEMBL3351261). ChEMBL records 4 weak 48h MTT cytotoxicity IC50 values in human cancer lines: HCT116 = 18.6 ug/mL (~63.4 uM), MCF7 = 24.4 ug/mL (~83.2 uM), HeLa = 29.1 ug/mL (~99.2 uM), and HepG2 = 39.9 ug/mL (~136.0 uM). ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL3310195. Zero human PK, Cmax, fu, %F, 15-PGDH IC50, or hERG data are available.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, favorable Ro5/low lipophilicity (ALogP 2.16, RotB 1, QED 0.7213), 0 PAINS/Brenk alerts, and only weak high-micromolar cytotoxicity (63-136 uM) rather than potent nanomolar/low-micromolar toxicity.

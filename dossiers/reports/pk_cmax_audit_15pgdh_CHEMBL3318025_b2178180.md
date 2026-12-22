<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318025 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL3318025

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL3318025` (CID 53239375)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL3318025`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 22` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 380.45 Da | **ALogP:** 4.23 | **TPSA:** 85.37 A2
- **HBD / HBA / RotB:** 2 / 5 / 4
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7073
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL3318025 (PubChem CID 53239375) is a preclinical (7-aryl-1,5-naphthyridin-2-yl)urea characterized across 22 ChEMBL entries in PMID:25022204 (doc CHEMBL3351448). Antiproliferative IC50 is > 50000.0 nM across 5 human cancer cell lines (HCT116, MDA-MB-468, PC3, A549, U87MG). Biochemical kinase screening shows Aurora B IC50 = 805.0 nM (pChEMBL 6.09), ERK2 IC50 = 1720.0 nM (5.76), YES IC50 = 85540.0 nM (4.07), and > 100000.0 nM on PIM1, HIPK1, KDR, TrkA, c-Abl. Experimental ADME in ChEMBL shows low aqueous solubility = 8500.0 nM (8.5 uM in PBS pH 7.4 + 1% BSA), LogD = 3.2 (CHI = 88.8), and mouse liver microsome stability = 70.4% remaining at 1 h, while mouse plasma stability, Caco-2 permeability, CYP3A4, and hERG are 'Not Determined'. ClinicalTrials.gov = 0, OpenFDA = 404, 0 human PK.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human trials/PK/Cmax/fu/%F, confirmed non-cytotoxicity (> 50 uM across 5 human cell lines), 0 RDKit PAINS/Brenk alerts, and low aqueous solubility (8.5 uM) limiting free exposure; 805 nM Aurora B / 1720 nM ERK2 off-target selectivity and hERG/Caco-2 remain to be tested.

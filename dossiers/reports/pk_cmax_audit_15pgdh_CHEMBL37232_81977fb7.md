<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL37232 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL37232

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Molecule:** `CHEMBL37232` (CID 20537508)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL37232`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 4` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 337.34 Da | **ALogP:** 1.78 | **TPSA:** 125.55 A2
- **HBD / HBA / RotB:** 3 / 6 / 4
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.6661
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL37232 is a preclinical N-(5-tetrazolyl)-6-phenyl-2-pyridinecarboxamide reported in 1983 antiallergic passive cutaneous anaphylaxis (PCA) screening (PMID:6137568, doc CHEMBL1122378; PubChem CID 20537508). ChEMBL lists 4 rat PCA entries: 32.0% inhibition at 3.0 mg/kg oral (noted as not statistically significant) and 3 'Not Determined' entries at 0.3, 1, and 10 mg/kg p.o. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL37232. Zero human PK, Cmax, fu, %F, 15-PGDH IC50, or hERG data exist. High TPSA (125.55 A2) with an acidic tetrazole favors low passive membrane permeability.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, high polar surface area (TPSA 125.55 A2) limiting passive absorption, 0 PAINS/Brenk alerts, and no potent off-target, cytotoxicity, or hERG alert in ChEMBL or literature.

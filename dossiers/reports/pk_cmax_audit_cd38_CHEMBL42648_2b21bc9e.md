<!-- task_key=pk_cmax_audit:cd38_CHEMBL42648 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL42648

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `cd38` | **Molecule:** `CHEMBL42648` (CID 14913760)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL42648`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 5` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 434.44 Da | **ALogP:** 4.13 | **TPSA:** 73.80 A2
- **HBD / HBA / RotB:** 2 / 5 / 3
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7622
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL42648 (PubChem CID 14913760) is a preclinical 3'-benzoylurea derivative of the tetramisole/levamisole scaffold tested as a nematocide in mice (PMID:2033588, doc CHEMBL1125904). ChEMBL records 5 in vivo mouse Heligmosomoides polygyrus worm-reduction entries (100.0%, 100.0%, 96.0%, 43.0%, 0.0% across doses). ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL42648. Zero mammalian target bioactivities, zero cytotoxicity/hERG measurements, and zero human PK, Cmax, fu, %F, or CD38 IC50 data exist.

### 4. Audit Verdict Rationale
Assigned PK_LOW_EXPOSURE: 0 human PK/Cmax/fu/%F, 0 RDKit PAINS/Brenk alerts, and no ChEMBL mammalian cytotoxicity, hERG, or potent host off-target measurements (though mammalian toxicology would be required before progression given the veterinary levamisole-benzoylurea scaffold).

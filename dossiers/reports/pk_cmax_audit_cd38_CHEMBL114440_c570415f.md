<!-- task_key=pk_cmax_audit:cd38_CHEMBL114440 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL114440

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `cd38` | **Molecule:** `CHEMBL114440` (CID 10970293)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL114440`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 1` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 354.80 Da | **ALogP:** 3.51 | **TPSA:** 86.88 A2
- **HBD / HBA / RotB:** 3 / 4 / 2
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.6145
- **PAINS:** 0 alerts | **Brenk:** phthalimide

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL114440 (PubChem CID 10970293) is a preclinical 2-(4-chlorophenylamino)-6,6-dimethyl-1,6-dihydroimidazo[4,5-h]isoquinoline-7,9-dione from an Lck kinase series (PMID:12139450, doc CHEMBL1135526). Its sole ChEMBL bioactivity record is human p56 Lck IC50 > 40000.0 nM (inactive). RDKit structural alert screening flags a Brenk 'phthalimide' cyclic dicarboximide motif. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL114440, and 0 human PK, Cmax, fu, %F, CD38 IC50, or hERG data are available.

### 4. Audit Verdict Rationale
Assigned PK_SAFETY_BLOCK because RDKit explicitly triggers the Brenk 'phthalimide' reactive/toxic structural alert (cyclic imide moiety associated with hydrolytic instability and thalidomide-class teratogenicity/toxicity risk) alongside 0 human PK/safety data.

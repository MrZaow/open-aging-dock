<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96045 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL96045 (`15pgdh_CHEMBL96045`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 23586693)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 338.36 Da | **ALogP:** 2.604 | **TPSA:** 64.8 A^2
- **HBD / HBA / RotB:** 0 / 6 / 4 | **Ro5 Violations:** 0 | **QED:** 0.7285
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `BDTQYJXWOJCUCW-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2652` (cGMP-dependent 3',5'-cyclic phosphodiesterase): Basal inhibition = 22.0 % [doc `CHEMBL1148432`, assay `CHEMBL762549`]
- `CHEMBL241` (cGMP-inhibited 3',5'-cyclic phosphodiesterase 3A): Inhibition = 19.0 % [doc `CHEMBL1138146`, assay `CHEMBL862393`]
- **Verified Literature:** PMID:16290931 (2006, `CHEMBL1138146`), PMID:15125945 (2004, `CHEMBL1148432`)

### 4. PK / Safety Assessment
CHEMBL96045 is a preclinical catalog 2-morpholinochromone (PubChem CID 23586693; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit profiling shows favorable oral-like physchem (MW 338.36 Da, ALogP 2.604, TPSA 64.80 A^2, HBD 0, HBA 6, RotB 4, 0 Ro5 violations, QED 0.7285) and 0 PAINS/Brenk alerts. ChEMBL records two single-concentration screening points at 50 uM: 22.0% basal inhibition of human platelet PDE2 (`CHEMBL2652`, PMID:15125945) and 19.0% inhibition of PDE3A (`CHEMBL241`, PMID:16290931). Because human systemic exposure, plasma protein binding (fu), oral bioavailability (%F), and on-target 15-PGDH IC50 are uncharacterized, free Cmax reachability cannot be established.

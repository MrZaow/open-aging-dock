<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95242 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL95242 (`15pgdh_CHEMBL95242`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 21460176)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 345.4 Da | **ALogP:** 3.338 | **TPSA:** 42.68 A^2
- **HBD / HBA / RotB:** 0 / 4 / 1 | **Ro5 Violations:** 0 | **QED:** 0.6346
- **PAINS:** 0 | **Brenk:** triple_bond | **InChIKey:** `RNWDPCWPACKYHX-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2652` (cGMP-dependent 3',5'-cyclic phosphodiesterase): Basal inhibition = 44.0 % [doc `CHEMBL1148432`, assay `CHEMBL762549`]
- `CHEMBL241` (cGMP-inhibited 3',5'-cyclic phosphodiesterase 3A): Inhibition = 44.0 % [doc `CHEMBL1138146`, assay `CHEMBL862393`]
- **Verified Literature:** PMID:16290931 (2006, `CHEMBL1138146`), PMID:15125945 (2004, `CHEMBL1148432`)

### 4. PK / Safety Assessment
CHEMBL95242 is a preclinical catalog 2-morpholinochromone (PubChem CID 21460176; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit flags a Brenk `triple_bond` structural alert due to its internal phenylethynyl alkyne substituent, which carries CYP oxidative bioactivation / mechanism-based inactivation risk. ChEMBL records two 50 uM screening measurements: 44.0% basal inhibition of human platelet PDE2 (`CHEMBL2652`, PMID:15125945) and 44.0% inhibition of PDE3A (`CHEMBL241`, PMID:16290931). With 0 human PK data and an explicit Brenk reactive alkyne alert, chronic systemic progression is blocked.

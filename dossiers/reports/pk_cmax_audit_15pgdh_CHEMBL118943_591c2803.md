<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118943 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL118943 (`15pgdh_CHEMBL118943`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 11382644)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 353.85 Da | **ALogP:** 4.918 | **TPSA:** 29.54 A^2
- **HBD / HBA / RotB:** 0 / 3 / 3 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.7841
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** Ketone (MLSMR)
- **InChIKey:** `UEQYRWZSGCCNFX-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL1787` (3-oxo-5-alpha-steroid 4-dehydrogenase 1 / 5alphaR-1, *Homo sapiens*): `IC50 = 93.0 nM` (`CHEMBL810259`) and `93.33 nM` (`CHEMBL812007`, `pChEMBL = 7.03`) [doc `CHEMBL1148350`]
- `CHEMBL2362975` (Experimental partition coefficient): `LogP = 5.35` [doc `CHEMBL1148350`, assay `CHEMBL858280`]
- **Verified Literature:** PMID:15214782 (2004, *J Med Chem*, `CHEMBL1148350`)

### 4. PK / Safety Assessment
CHEMBL118943 (PubChem CID 11382644; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit gives MW 353.85 Da, ALogP 4.918, TPSA 29.54 A^2, QED 0.7841 (0 PAINS/Brenk; ChEMBL MLSMR `Ketone` alert), while ChEMBL records measured `LogP = 5.35`. Critically, ChEMBL (`CHEMBL1148350`, PMID:15214782) documents sub-100 nM off-target inhibition of human steroid 5-alpha-reductase type 1 (`CHEMBL1787`, `IC50 = 93.0-93.33 nM`, `pChEMBL = 7.03`). Anti-androgenic 5alphaR-1 blockade poses endocrine, muscle, and bone adverse effects incompatible with aging/sarcopenia regeneration.

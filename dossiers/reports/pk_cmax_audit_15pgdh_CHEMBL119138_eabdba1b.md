<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL119138 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL119138 (`15pgdh_CHEMBL119138`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 11429133)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 387.4 Da | **ALogP:** 5.284 | **TPSA:** 29.54 A^2
- **HBD / HBA / RotB:** 0 / 3 / 3 | **Formal Charge:** 0 | **Ro5 Violations:** 1 | **QED:** 0.7173
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** Ketone (MLSMR)
- **InChIKey:** `OGCZNWZGLDLKML-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL1787` (3-oxo-5-alpha-steroid 4-dehydrogenase 1 / 5alphaR-1, *Homo sapiens*): `IC50 = 83.7 nM` (`CHEMBL810259`) and `83.18 nM` (`CHEMBL812007`, `pChEMBL = 7.08`) [doc `CHEMBL1148350`]
- `CHEMBL2362975` (Experimental partition coefficient): `LogP = 5.52` [doc `CHEMBL1148350`, assay `CHEMBL858280`]
- **Verified Literature:** PMID:15214782 (2004, *J Med Chem*, `CHEMBL1148350`)

### 4. PK / Safety Assessment
CHEMBL119138 (PubChem CID 11429133; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit flags 1 Ro5 violation (`ALogP = 5.284 > 5`, MW 387.4 Da, TPSA 29.54 A^2, QED 0.7173; ChEMBL MLSMR `Ketone` alert), matching the high measured `LogP = 5.52`. ChEMBL (`CHEMBL1148350`, PMID:15214782) demonstrates sub-100 nM off-target inhibition of human steroid 5-alpha-reductase type 1 (`CHEMBL1787`, `IC50 = 83.18-83.7 nM`, `pChEMBL = 7.08`). Anti-androgenic off-target activity and excessive lipophilicity block chronic development.

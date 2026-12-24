<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115994 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115994 (`15pgdh_CHEMBL115994`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 5331002)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 325.29 Da | **ALogP:** 3.367 | **TPSA:** 67.01 A^2
- **HBD / HBA / RotB:** 2 / 3 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.8856
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `YFXWYMXXKFMSOB-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2094128` / `CHEMBL301` (CDK2/cyclin A, *Homo sapiens*): `IC50 = 66.99-67.0 nM` (`pChEMBL = 7.17`) [docs `CHEMBL1148336`, `CHEMBL1140962`; assays `CHEMBL658020`, `CHEMBL951804`]
- `CHEMBL614004` (A2780 ovarian carcinoma, *Homo sapiens*): `IC50 = 4990.0 nM` (`pChEMBL = 5.30`) [doc `CHEMBL1148336`, assay `CHEMBL622591`]
- **Verified Literature:** PMID:15189033 (2004, `CHEMBL1148336`), PMID:18037537 (2008, `CHEMBL1140962`)

### 4. PK / Safety Assessment
CHEMBL115994 (PubChem CID 5331002; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), 0 direct EuropePMC ID hits, and 0 human PK/Cmax/fu/%F data. Despite favorable RDKit properties (MW 325.29 Da, ALogP 3.367, TPSA 67.01 A^2, Ro5=0, QED 0.8856, 0 PAINS/Brenk alerts), ChEMBL (`CHEMBL1148336`, PMID:15189033; `CHEMBL1140962`, PMID:18037537) confirms potent nanomolar off-target inhibition of human CDK2/cyclin A (`IC50 = 66.99-67.0 nM`) alongside micromolar A2780 antiproliferative activity (`IC50 = 4990.0 nM`). Sub-100 nM G1/S cell-cycle kinase blockade is incompatible with regenerative 15-PGDH therapy.

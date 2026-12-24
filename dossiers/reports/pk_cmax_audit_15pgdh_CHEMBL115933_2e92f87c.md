<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115933 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115933 (`15pgdh_CHEMBL115933`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 5331003)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 317.39 Da | **ALogP:** 4.135 | **TPSA:** 57.78 A^2
- **HBD / HBA / RotB:** 2 / 2 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.7429
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `FQJFTSMSJXOYME-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2094128` / `CHEMBL301` (CDK2/cyclin A, *Homo sapiens*): `IC50 = 55.98-56.0 nM` (`pChEMBL = 7.25`) [docs `CHEMBL1148336`, `CHEMBL1140962`; assays `CHEMBL658020`, `CHEMBL951804`]
- `CHEMBL614004` (A2780 ovarian carcinoma, *Homo sapiens*): `IC50 = 111.0 nM` (`pChEMBL = 6.96`) [doc `CHEMBL1148336`, assay `CHEMBL622591`]
- `CHEMBL3559692` (CDK12, *Homo sapiens*): `66.0 %` inhibition at 2000 nM [doc `CHEMBL6114995`, assay `CHEMBL6117401`]
- Preclinical ADMET (`CHEMBL5244278`, PMID:34591488): hERG (`CHEMBL240`) `IC50 > 30000.0 nM`; CYP3A4 (`CHEMBL340`) `IC50 > 20000.0 nM`; RLM `CL = 48.0 mL.min-1.kg-1`; pH 6.8 solubility `< 4.0 nM` (FaSSIF `6.0 nM`); LogD `4.4`; PAMPA `-3.9 x 10^-6 cm/s`
- **Verified Literature:** PMID:15189033 (2004), PMID:18037537 (2008), PMID:34591488 (2021), PMID:39955845 (2025)

### 4. PK / Safety Assessment
CHEMBL115933 (PubChem CID 5331003; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. Despite clean hERG (`>30000 nM`) and CYP3A4 (`>20000 nM`) margins (`CHEMBL5244278`, PMID:34591488) and Ro5=0 (MW 317.39, ALogP 4.135, TPSA 57.78 A^2, QED 0.7429, 0 PAINS/Brenk), it exhibits potent human CDK2/cyclin A inhibition (`IC50 = 55.98-56.0 nM`) and strong A2780 cytotoxicity (`IC50 = 111.0 nM`, PMID:15189033), alongside extreme insolubility (`<4.0 nM` at pH 6.8, `6.0 nM` FaSSIF) and moderate-high RLM clearance (`48.0 mL/min/kg`). Antimitotic CDK2 cytotoxicity and nanomolar insolubility block chronic systemic candidacy.

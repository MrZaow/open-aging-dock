<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118973 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL118973 (`15pgdh_CHEMBL118973`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10892838)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 329.4 Da | **ALogP:** 4.298 | **TPSA:** 46.92 A^2
- **HBD / HBA / RotB:** 1 / 2 / 4 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.6067
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `JPDVZFGZORGXAL-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL4561` (Neuropeptide Y receptor type 5, *Homo sapiens*): `IC50 = 33.0 nM` (`pChEMBL = 7.48`) [doc `CHEMBL1135535`, assay `CHEMBL755166`]
- `CHEMBL2362975` (AstraZeneca DMPK, `CHEMBL3301361`): `LogD7.4 = 3.8` (`CHEMBL3301363`); pH 7.4 solubility = `11000.0 nM` (`CHEMBL3301364`)
- **Verified Literature:** PMID:12139462 (2002, *J Med Chem*, `CHEMBL1135535`)

### 4. PK / Safety Assessment
CHEMBL118973 (PubChem CID 10892838; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. Although RDKit shows Ro5=0 (MW 329.4 Da, ALogP 4.298, TPSA 46.92 A^2, QED 0.6067, 0 PAINS/Brenk) and AstraZeneca DMPK (`CHEMBL3301361`) measures `LogD7.4 = 3.8` and pH 7.4 solubility `11000.0 nM`, ChEMBL (`CHEMBL1135535`, PMID:12139462) confirms potent human NPY5 receptor affinity (`IC50 = 33.0 nM`, `pChEMBL = 7.48`). Furthermore, PMID:12139462 explicitly reports poor bioavailability and potential toxicity concerns from the embedded aminocarbazole fragment.

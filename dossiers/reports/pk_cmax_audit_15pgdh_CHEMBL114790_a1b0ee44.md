<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114790 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL114790 (`15pgdh_CHEMBL114790`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 5331005)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 331.42 Da | **ALogP:** 4.444 | **TPSA:** 57.78 A^2
- **HBD / HBA / RotB:** 2 / 2 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.7258
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `YUZFQJVRZIQCGL-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2094128` (Cyclin-dependent kinase 2/cyclin A, *Homo sapiens*): `IC50 = 9.0 nM` (`pChEMBL = 8.05`) [doc `CHEMBL1148336`, assay `CHEMBL658020`]
- `CHEMBL614004` (A2780 ovarian carcinoma, *Homo sapiens*): `IC50 = 205.0 nM` (`pChEMBL = 6.69`) [doc `CHEMBL1148336`, assay `CHEMBL622591`]
- **Verified Literature:** PMID:15189033 (2004, *J Med Chem*, `CHEMBL1148336`)

### 4. PK / Safety Assessment
CHEMBL114790 is a preclinical catalog 3-aminopyrazole derivative (PubChem CID 5331005; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), 0 EuropePMC direct ID hits, and 0 human PK/Cmax/fu/%F data. Although RDKit shows Ro5=0 (MW 331.42 Da, ALogP 4.444, TPSA 57.78 A^2, QED 0.7258) and 0 PAINS/Brenk alerts, ChEMBL (`CHEMBL1148336`, PMID:15189033) documents potent single-digit nanomolar inhibition of human CDK2/cyclin A (`CHEMBL2094128`, IC50 = 9.0 nM) and potent antiproliferative cytotoxicity in human A2780 cells (`CHEMBL614004`, IC50 = 205.0 nM). Systemic antimitotic CDK2 blockade is unsafe for chronic pro-regenerative 15-PGDH dosing.

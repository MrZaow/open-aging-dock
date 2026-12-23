<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL27065 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL27065 (`15pgdh_CHEMBL27065`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10357554)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 302.36 Da | **ALogP:** 3.245 | **TPSA:** 72.2 A^2
- **HBD / HBA / RotB:** 1 / 4 / 3 | **Ro5 Violations:** 0 | **QED:** 0.8058
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `ZEOXLCVRBAOHIV-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL252` (Endothelin-1 receptor): IC50 = 440.0 nM (pChEMBL=6.36) [doc `CHEMBL1129771`, assay `CHEMBL682103`]
- `CHEMBL1785` (Endothelin receptor type B): IC50 = 49000.0 nM (pChEMBL=4.31) [doc `CHEMBL1129771`, assay `CHEMBL677273`]
- `CHEMBL4566` (Endothelin-1 receptor): IC50 = 3100.0 nM (pChEMBL=5.51) [doc `CHEMBL1128243`, assay `CHEMBL676097`]
- `CHEMBL4566` (Endothelin-1 receptor): IC50 = 20000.0 nM (pChEMBL=4.70) [doc `CHEMBL1128709`, assay `CHEMBL674069`]
- `CHEMBL252` (Endothelin-1 receptor): IC50 = 20000.0 nM (pChEMBL=4.70) [doc `CHEMBL1127313`, assay `CHEMBL877809`]
- **Verified Literature:** PMID:8308857 (1994, `CHEMBL1127313`), PMID:7861414 (1995, `CHEMBL1128243`), PMID:7731020 (1995, `CHEMBL1128709`)

### 4. PK / Safety Assessment
CHEMBL27065 is a preclinical catalog N-(3,4-dimethylisoxazol-5-yl)naphthalene-1-sulfonamide (PubChem CID 10357554; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. Although RDKit shows clean Ro5 0 (MW 302.36 Da, ALogP 3.245, TPSA 72.20 A^2, QED 0.8058) and 0 PAINS/Brenk alerts, ChEMBL records five endothelin-receptor binding assays: human ETA (`CHEMBL252`, `CHEMBL1129771`) IC50 = 440.0 nM (pChEMBL = 6.36), rat ETA (`CHEMBL4566`) IC50 = 3100.0 nM (PMID:7861414) and 20000.0 nM (PMID:7731020, PMID:8308857), and human ETB (`CHEMBL1785`) IC50 = 49000.0 nM. Sub-micromolar human ETA receptor blockade carries well-known class safety risks (teratogenicity, fluid retention, hypotension, and hepatotoxicity).

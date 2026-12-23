<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318565 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3318565 (`15pgdh_CHEMBL3318565`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 26519893)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 372.43 Da | **ALogP:** 2.67 | **TPSA:** 66.4 A^2
- **HBD / HBA / RotB:** 0 / 5 / 4 | **Ro5 Violations:** 0 | **QED:** 0.659
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `XSVCSTWGLNNVQX-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL3317335` (Sodium-dependent proline transporter): IC50 = 2700.0 nM (pChEMBL=5.57) [doc `CHEMBL3352673`, assay `CHEMBL3370229`]
- **Verified Literature:** PMID:25037917 (2014, `CHEMBL3352673`)

### 4. PK / Safety Assessment
CHEMBL3318565 is a preclinical catalog compound (PubChem CID 26519893; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit yields clean drug-like descriptors (MW 372.43 Da, ALogP 2.670, TPSA 66.40 A^2, HBD 0, HBA 5, RotB 4, 0 Ro5 violations, QED 0.6590) with 0 PAINS and 0 Brenk alerts. ChEMBL contains one assay (`CHEMBL3370229`, PMID:25037917): micromolar inhibition of human high-affinity L-proline transporter (`CHEMBL3317335`, IC50 = 2700.0 nM, pChEMBL = 5.57 in COS1 cells). No in vivo PK, clearance, %F, or free Cmax data are available to support chronic target engagement.

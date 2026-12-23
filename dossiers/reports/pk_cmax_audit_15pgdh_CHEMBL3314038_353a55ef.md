<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3314038 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3314038 (`15pgdh_CHEMBL3314038`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 72194571)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 418.34 Da | **ALogP:** 3.66 | **TPSA:** 66.56 A^2
- **HBD / HBA / RotB:** 2 / 3 / 4 | **Ro5 Violations:** 0 | **QED:** 0.7453
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `MFYCJZYFTKMTSM-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL1741186` (Nuclear receptor ROR-gamma): EC50 < 10000.0 nM [doc `CHEMBL3351629`, assay `CHEMBL3370833`]
- `CHEMBL1741186` (Nuclear receptor ROR-gamma): EC50 < 10000.0 nM [doc `CHEMBL3351629`, assay `CHEMBL3369185`]
- **Verified Literature:** PMID:24502334 (2014, `CHEMBL3351629`)

### 4. PK / Safety Assessment
CHEMBL3314038 is a preclinical catalog hexafluoroisopropanol-substituted indoline-5-carboxamide (PubChem CID 72194571; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit computes MW 418.34 Da, ALogP 3.660, TPSA 66.56 A^2, HBD 2, HBA 3, RotB 4, 0 Ro5 violations, QED 0.7453, and 0 PAINS/Brenk alerts. ChEMBL records two censored functional endpoints (`CHEMBL3351629`, PMID:24502334): inverse agonist suppression of IL-17A and IL-17F in a human skin model via ROR-gamma (`CHEMBL1741186`) at EC50 < 10000.0 nM. Without exact potency, human PK, %F, or free Cmax measurements, systemic exposure and therapeutic index cannot be verified (also noting potential IL-17 immunosuppressive liability if RORc potency is sub-micromolar).

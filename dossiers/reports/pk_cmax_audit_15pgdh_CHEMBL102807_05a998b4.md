<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102807 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL102807 (`15pgdh_CHEMBL102807`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10783717)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 345.41 Da | **ALogP:** 3.102 | **TPSA:** 79.27 A^2
- **HBD / HBA / RotB:** 2 / 5 / 4 | **Ro5 Violations:** 0 | **QED:** 0.7614
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `KJCLPXFGPVCAKL-ZDUSSCGKSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2094125` (Phosphodiesterase 3): IC50 > 1000.0 nM [doc `CHEMBL1129295`, assay `CHEMBL764839`]
- `CHEMBL5129` (Phosphodiesterase 3B): IC50 = 3000.0 nM (pChEMBL=5.52) [doc `CHEMBL1129295`, assay `CHEMBL764834`]
- `CHEMBL612545` (Unchecked): IC50 > 10000.0 nM [doc `CHEMBL1129295`, assay `CHEMBL762139`]
- `CHEMBL3478` (cGMP-specific 3',5'-cyclic phosphodiesterase): IC50 = 1000.0 nM (pChEMBL=6.00) [doc `CHEMBL1129295`, assay `CHEMBL761835`]
- **Verified Literature:** PMID:8568820 (1996, `CHEMBL1129295`), PMID:1893496 (1991, KF15232 EuropePMC)

### 4. PK / Safety Assessment
CHEMBL102807 (`(+)-KF15232`, CAS 174232-20-3, PubChem CID 10783717; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. Although RDKit shows Ro5 0 (MW 345.41 Da, ALogP 3.102, TPSA 79.27 A^2, QED 0.7614) and 0 PAINS/Brenk alerts, ChEMBL (`CHEMBL1129295`, PMID:8568820) and PMID:1893496 document potent cardiotonic / myofibrillar Ca2+-sensitizing and phosphodiesterase inhibitory pharmacology: bovine arterial PDE5 IC50 = 1000.0 nM (pChEMBL = 6.00), bovine PDE3B IC50 = 3000.0 nM (pChEMBL = 5.52), canine heart PDE3 IC50 > 1000.0 nM, and PDE4 IC50 > 10000.0 nM. Chronic systemic dosing of 6-aryl-4,5-dihydro-3(2H)-pyridazinone PDE3/inotropic agents carries severe arrhythmia and cardiovascular mortality class risk.

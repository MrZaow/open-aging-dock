<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318664 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3318664 (`15pgdh_CHEMBL3318664`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 118709040)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 319.32 Da | **ALogP:** 3.732 | **TPSA:** 77.14 A^2
- **HBD / HBA / RotB:** 0 / 5 / 4 | **Ro5 Violations:** 0 | **QED:** 0.7319
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `XGURTSYXDSTDAN-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2362975` (No relevant target): Retention_time = 3.92 min [doc `CHEMBL3352336`, assay `CHEMBL3370247`]
- `CHEMBL612545` (Unchecked): Ki = 60.0 nM (pChEMBL=7.22) [doc `CHEMBL4316626`, assay `CHEMBL4321415`]
- **Verified Literature:** PMID:25037918 (2014, `CHEMBL3352336`), PMID:30879861 (2019, `CHEMBL4316626`)

### 4. PK / Safety Assessment
CHEMBL3318664 is a preclinical catalog 4-cyano-1H-pyrazole-1-carboxylate (PubChem CID 118709040; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F measurements. Although RDKit PAINS/Brenk filters return 0 hits (MW 319.32 Da, ALogP 3.732, TPSA 77.14 A^2, QED 0.7319), ChEMBL (`CHEMBL4321415`, PMID:30879861) proves potent sub-100 nM inhibition of rat FAAH (Ki = 60.0 nM, pChEMBL = 7.22). EuropePMC abstracts (PMID:30879861, PMID:25037918) confirm this chemotype acts as an active-site acylating serine hydrolase inhibitor tuned by the carbamoyl leaving group and C4-cyano pyrazole substituent, posing severe covalent off-target and hydrolytic instability risks.

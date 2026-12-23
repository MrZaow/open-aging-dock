<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96744 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL96744 (`15pgdh_CHEMBL96744`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 44327324)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 279.39 Da | **ALogP:** 3.031 | **TPSA:** 31.92 A^2
- **HBD / HBA / RotB:** 1 / 2 / 3 | **Ro5 Violations:** 0 | **QED:** 0.8758
- **PAINS:** 0 | **Brenk:** triple_bond | **InChIKey:** `ZALGNZKPJDVGDG-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL342` (Glutamate receptor ionotropic, NMDA 3A): IC50 = 1400.0 nM (pChEMBL=5.85) [doc `CHEMBL1131994`, assay `CHEMBL753013`]
- `CHEMBL2096666` (Glutamate NMDA receptor; Grin1/Grin2b): IC50 = 810.0 nM (pChEMBL=6.09) [doc `CHEMBL1131994`, assay `CHEMBL750403`]
- `CHEMBL401` (Glutamate receptor ionotropic, NMDA 2C): IC50 = 5000.0 nM (pChEMBL=5.30) [doc `CHEMBL1131994`, assay `CHEMBL752247`]
- **Verified Literature:** PMID:10522697 (1999, `CHEMBL1131994`)

### 4. PK / Safety Assessment
CHEMBL96744 is a preclinical catalog 4-benzyl/phenyl-piperidine alkynyl-imidazole (PubChem CID 44327324; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit flags a Brenk `triple_bond` alert alongside highly CNS-penetrant physchem (MW 279.39 Da, ALogP 3.031, TPSA 31.92 A^2, QED 0.8758). ChEMBL (`CHEMBL1131994`, PMID:10522697) confirms potent antagonism across NMDA receptor subtypes: NR1A/2B IC50 = 810.0 nM (pChEMBL = 6.09), NR1A/2A IC50 = 1400.0 nM (pChEMBL = 5.85), and NR1A/2C IC50 = 5000.0 nM (pChEMBL = 5.30), with oral CNS efficacy potentiating L-DOPA in 6-OHDA-lesioned rats. Sub-micromolar CNS NMDA blockade creates major neurobehavioral safety liabilities for a peripheral target.

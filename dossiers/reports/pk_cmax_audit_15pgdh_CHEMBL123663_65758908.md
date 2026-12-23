<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123663 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL123663 (`15pgdh_CHEMBL123663`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 9929581)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 376.5 Da | **ALogP:** 4.413 | **TPSA:** 36.69 A^2
- **HBD / HBA / RotB:** 0 / 4 / 3 | **Ro5 Violations:** 0 | **QED:** 0.6345
- **PAINS:** 0 | **Brenk:** cumarine | **InChIKey:** `YLFQTNBHHNJQBL-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL219` (D(4) dopamine receptor): Ki = 227.0 nM (pChEMBL=6.64) [doc `CHEMBL1132384`, assay `CHEMBL671240`]
- **Verified Literature:** PMID:10479303 (1999, `CHEMBL1132384`)

### 4. PK / Safety Assessment
CHEMBL123663 is a preclinical catalog coumarin-piperazine derivative (PubChem CID 9929581; ChEMBL `max_phase`: null) with 0 studies on ClinicalTrials.gov and 0 FDA drug labels (OpenFDA 404). No human PK parameters (Cmax, fu, %F, t1/2) exist. In ChEMBL (`CHEMBL1132384`, PMID:10479303), it exhibits sub-micromolar affinity for cloned human Dopamine D4.2 receptor (`CHEMBL219`, Ki = 227.0 nM, pChEMBL = 6.64, CHO-K1 [3H]spiperone displacement). Combined with an RDKit Brenk `cumarine` structural alert and CNS-permissive physchem (TPSA 36.69 A^2, ALogP 4.413, MW 376.50 Da), chronic systemic exposure poses unacceptable CNS dopaminergic off-target and coumarin-scaffold toxicity risks without counter-screening.

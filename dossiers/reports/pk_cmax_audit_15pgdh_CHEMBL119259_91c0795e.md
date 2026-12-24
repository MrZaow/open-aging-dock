<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL119259 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL119259 (`15pgdh_CHEMBL119259`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 11220790)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 315.42 Da | **ALogP:** 4.856 | **TPSA:** 20.31 A^2
- **HBD / HBA / RotB:** 0 / 2 / 2 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.7379
- **PAINS:** 0 | **Brenk:** stilbene | **ChEMBL Structural Alerts:** stilbene (Dundee), Ketone (MLSMR), Dye 25 (MLSMR)
- **InChIKey:** `QAVWUNVDFXKYFK-FPLPWBNLSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL1787` (3-oxo-5-alpha-steroid 4-dehydrogenase 1 / 5alphaR-1, *Homo sapiens*): `IC50 = 14.2 nM` (`CHEMBL810259`) and `14.13 nM` (`CHEMBL812007`, `pChEMBL = 7.85`) [doc `CHEMBL1148350`]
- `CHEMBL2362975` (Experimental partition coefficient): `LogP = 5.54` [doc `CHEMBL1148350`, assay `CHEMBL858280`]
- **Verified Literature:** PMID:15214782 (2004, *J Med Chem*, `CHEMBL1148350`)

### 4. PK / Safety Assessment
CHEMBL119259 (PubChem CID 11220790; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit identifies a Brenk `stilbene` structural alert (confirmed by ChEMBL Dundee `stilbene` and MLSMR `Dye 25` / `Ketone` alerts) with low polarity (`TPSA = 20.31 A^2`, ALogP 4.856, measured `LogP = 5.54`). ChEMBL (`CHEMBL1148350`, PMID:15214782) further records potent off-target human 5-alpha-reductase type 1 inhibition (`CHEMBL1787`, `IC50 = 14.13-14.2 nM`, `pChEMBL = 7.85`), combining endocrine disruption with a photoreactive/metabolic stilbene alert.

<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL9968 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL9968` (`nlrp3_CHEMBL9968`, target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 44266194)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 431.58 Da | **ALogP:** 4.469 | **TPSA:** 41.93 A^2
- **HBD / HBA / RotB / Charge:** 1 / 4 / 5 / 0 | **Ro5 Violations:** 0 | **QED:** 0.7096
- **PAINS:** 0 | **Brenk:** Aliphatic_long_chain | **ChEMBL Alerts:** Dundee:Aliphatic long chain
- **InChIKey:** `XGNOSTNMNVXBPR-BVXCAPMKSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0 PubChem assays
- 0 ChEMBL bioactivities recorded.

### 4. PK / Safety Assessment
Preclinical catalog hexacyclic morphinan-oxetane derivative (`CHEMBL9968`, PubChem CID 44266194) with `max_phase: null`, 0 ClinicalTrials.gov records, 0 OpenFDA drug labels (HTTP 404), 0 EuropePMC publications, and 0 human PK measurements (`Cmax`, `fu`, `%F`, `t1/2`). ChEMBL records 0 bioactivity entries and PubChem lists 0 bioassay records. RDKit profiling yields MW 431.58 Da, ALogP 4.469, TPSA 41.93 A^2, HBD 1, HBA 4, RotB 5, formal charge 0, 0 Ro5 violations, QED 0.7096, 0 PAINS alerts, and 1 minor lipophilic-chain alert (`Brenk: Aliphatic_long_chain` / `Dundee: Aliphatic long chain` from the pentyl substituent). Although the low TPSA (41.93 A^2) and ALogP (4.469) suggest passive membrane/BBB permeability, the tertiary-amine morphinan-phenol core warrants opioid receptor (MOR/KOR/DOR) and hERG counter-screening alongside in vitro ADME (solubility, microsomal CLint, plasma fu) and NLRP3 potency validation.

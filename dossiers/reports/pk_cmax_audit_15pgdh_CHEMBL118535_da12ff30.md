<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118535 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL118535 (`15pgdh_CHEMBL118535`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 44345132)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 328.48 Da | **ALogP:** 3.611 | **TPSA:** 41.13 A^2
- **HBD / HBA / RotB:** 2 / 3 / 2 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.884
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `SKWFVNMXOGFNNC-VDSRIPIWSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- Direct ChEMBL activities on free base `CHEMBL118535`: 0; however, `CHEMBL1203194` (HCl salt, `molecule_hierarchy.parent_chembl_id = CHEMBL118535`, `active_chembl_id = CHEMBL118535`) records:
- `CHEMBL273` (5-hydroxytryptamine receptor 1A, *Rattus norvegicus* hippocampus): `IC50 = 28.0 nM` (`pChEMBL = 7.55`) [doc `CHEMBL1126894`, assay `CHEMBL615829`]; single-point screen `0.0000944 %` (`CHEMBL616294`)
- **Verified Literature:** PMID:7902439 (1993, `CHEMBL1126894`)

### 4. PK / Safety Assessment
CHEMBL118535 (PubChem CID 44345132; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), 0 direct EuropePMC ID hits, and 0 human PK/Cmax/fu/%F data. Although RDKit reports Ro5=0 (MW 328.48 Da, ALogP 3.611, TPSA 41.13 A^2, QED 0.884) and 0 PAINS/Brenk alerts, and the free base has 0 direct ChEMBL rows, ChEMBL `molecule_hierarchy` links it as `parent_chembl_id` and `active_chembl_id` of HCl salt `CHEMBL1203194`, which shows potent nanomolar affinity for the 5-HT1A receptor (`CHEMBL273`, `IC50 = 28.0 nM`, `pChEMBL = 7.55`, PMID:7902439) alongside CNS-permissive TPSA (41.13 A^2).

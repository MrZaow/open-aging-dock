<!-- task_key=pk_cmax_audit:nnmt_CHEMBL109498 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL109498` (`nnmt_CHEMBL109498`, target `nnmt`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 11149841)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 268.28 Da | **ALogP:** 3.994 | **TPSA:** 28.68 A^2
- **HBD / HBA / RotB / Charge:** 1 / 1 / 5 / 0 | **Ro5 Violations:** 0 | **QED:** 0.8159
- **PAINS:** 0 | **Brenk:** Aliphatic_long_chain | **ChEMBL Alerts:** Dundee:Aliphatic long chain
- **InChIKey:** `BEIQLZSLCJDKHP-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 1/3 active PubChem assays
- `CHEMBL4124` (Histamine H3 receptor): `Ki` = 38.0 nM (`pChEMBL=7.42`) [doc `CHEMBL1149177`, assay `CHEMBL698418`, PMID:15163206]
- `CHEMBL375` (Mus musculus): `ED50` = 6.5 mg.kg-1 [doc `CHEMBL1149177`, assay `CHEMBL718650`, PMID:15163206]
- `CHEMBL375` (Mus musculus): `Intrinsic activity` = 0.0 [doc `CHEMBL1149177`, assay `CHEMBL719369`, PMID:15163206]

### 4. PK / Safety Assessment
Preclinical catalog 4-[4-(3-trifluoromethylphenyl)butyl]-1H-imidazole (`CHEMBL109498`, PubChem CID 11149841) with `max_phase: null`, 0 ClinicalTrials.gov records, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit computes MW 268.28 Da, ALogP 3.994, TPSA 28.68 A^2, HBD 1, HBA 1, RotB 5, 0 Ro5 violations, QED 0.8159, 0 PAINS, and `Brenk: Aliphatic_long_chain` (`Dundee: Aliphatic long chain`). ChEMBL (`CHEMBL1149177`, `PMID:15163206`, 2004) and PubChem (`AID 89718`, active; 1/3 assays) document potent rat Histamine H3 receptor (`CHEMBL4124`) affinity (`Ki = 38.0 nM`, `pChEMBL = 7.42`, `CHEMBL698418`), functional antagonism (`Intrinsic activity = 0.0` relative to imetit, `CHEMBL719369`), and oral mouse CNS engagement (`ED50 = 6.5 mg/kg` PO for brain N-methylhistamine inhibition, `CHEMBL718650`). Nanomolar CNS H3 off-target potency (TPSA 28.68 A^2) blocks chronic systemic progression.

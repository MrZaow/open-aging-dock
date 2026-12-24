<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117004 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL117004 (`15pgdh_CHEMBL117004`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 11792257)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 351.45 Da | **ALogP:** 4.744 | **TPSA:** 55.4 A^2
- **HBD / HBA / RotB:** 1 / 3 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.625
- **PAINS:** 0 | **Brenk:** phenol_ester | **ChEMBL Structural Alerts:** phenol ester (Dundee), Ester (MLSMR)
- **InChIKey:** `FMSSZDIKCKZIRN-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL3572` (Cholesteryl ester transfer protein, *Homo sapiens*): `IC50 > 300000.0 nM` (inactive) [doc `CHEMBL1133653`, assay `CHEMBL665927`]
- **Verified Literature:** PMID:11000011 (2000, *J Med Chem*, `CHEMBL1133653`)

### 4. PK / Safety Assessment
CHEMBL117004 (PubChem CID 11792257; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), 0 direct EuropePMC ID hits, and 0 human PK/Cmax/fu/%F data. Its sole ChEMBL bioactivity (`CHEMBL665927`, PMID:11000011) is an inactive human CETP assay (`IC50 > 300000.0 nM`). Crucially, both RDKit Brenk (`phenol_ester`) and ChEMBL structural alerts (Dundee `phenol ester`, MLSMR `Ester`) flag the labile O-acyl phenylacetamide ester, which undergoes rapid plasma/hepatic esterase hydrolysis to release a 2-acylaminophenol metabolite carrying reactive-metabolite/hepatorenal class liability.

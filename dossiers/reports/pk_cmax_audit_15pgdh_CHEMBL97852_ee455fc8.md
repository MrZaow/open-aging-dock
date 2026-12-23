<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97852 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL97852 (`15pgdh_CHEMBL97852`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10405941)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 355.79 Da | **ALogP:** 1.892 | **TPSA:** 116.89 A^2
- **HBD / HBA / RotB:** 2 / 5 / 5 | **Ro5 Violations:** 0 | **QED:** 0.6776
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `OKVCGFLCIYOWSN-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL612886` (Eimeria acervulina): Reduction > 500.0 % [doc `CHEMBL1125210`, assay `CHEMBL660306`]
- `CHEMBL612854` (Eimeria tenella): Reduction > 500.0 % [doc `CHEMBL1125210`, assay `CHEMBL661565`]
- **Verified Literature:** PMID:1895303 (1991, `CHEMBL1125210`)

### 4. PK / Safety Assessment
CHEMBL97852 is a preclinical catalog 5-amino-1,2,3-triazole-4-carboxamide (PubChem CID 10405941; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit shows MW 355.79 Da, ALogP 1.892, elevated polar surface area (TPSA 116.89 A^2), HBD 2, HBA 5, RotB 5, 0 Ro5 violations, QED 0.6776, and 0 PAINS/Brenk alerts. ChEMBL lists only two avian phenotypic tests in chicken (`CHEMBL660306` vs *Eimeria acervulina*, `CHEMBL661565` vs *Eimeria tenella*, >500% reduction, PMID:1895303), with zero mammalian target or PK measurements. Note that lead analog L-651,582 in PMID:1895303 showed tissue residues and calcium-entry interference; human PK and safety of CHEMBL97852 remain uncharacterized.

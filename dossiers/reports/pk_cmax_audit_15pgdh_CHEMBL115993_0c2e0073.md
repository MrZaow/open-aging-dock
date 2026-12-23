<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115993 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115993 (`15pgdh_CHEMBL115993`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10691144)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 379.5 Da | **ALogP:** 5.129 | **TPSA:** 84.22 A^2
- **HBD / HBA / RotB:** 3 / 3 / 6 | **Ro5 Violations:** 1 | **QED:** 0.6085
- **PAINS:** 0 | **Brenk:** aniline | **InChIKey:** `MOWMOOJOGGRQIO-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL395` (HepG2): Activity = 58.0 % [doc `CHEMBL1129612`, assay `CHEMBL706295`]
- `CHEMBL3311` (Low-density lipoprotein receptor): EC50 = 3800.0 nM (pChEMBL=5.42) [doc `CHEMBL1129612`, assay `CHEMBL707778`]
- **Verified Literature:** PMID:8765518 (1996, `CHEMBL1129612`)

### 4. PK / Safety Assessment
CHEMBL115993 is a preclinical catalog compound (PubChem CID 10691144; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F measurements. RDKit identifies a Brenk `aniline` structural alert (unsubstituted primary 4-aminobenzamide) and 1 Lipinski Ro5 violation (ALogP = 5.129 > 5; MW 379.50 Da, TPSA 84.22 A^2, QED 0.6085). Primary aromatic amines pose well-known mutagenicity and CYP-mediated bioactivation risks unsuitable for chronic geroprotective dosing. In ChEMBL (`CHEMBL1129612`, PMID:8765518), it upregulates LDL receptor expression in human HepG2 hepatocytes (EC50 = 3800.0 nM, pChEMBL = 5.42; 58.0% activity at 3 uM).

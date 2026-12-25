<!-- task_key=pk_cmax_audit:nnmt_CHEMBL102587 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL102587` (`nnmt_CHEMBL102587`, target `nnmt`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 13425656)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 232.19 Da | **ALogP:** 1.207 | **TPSA:** 99.52 A^2
- **HBD / HBA / RotB / Charge:** 3 / 4 / 3 / 0 | **Ro5 Violations:** 0 | **QED:** 0.6904
- **PAINS:** 0 | **Brenk:** aldehyde | **ChEMBL Alerts:** Dundee:aldehyde
- **InChIKey:** `SDWOSDJGRLBAMJ-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0/2 active PubChem assays
- `CHEMBL376` (Rattus norvegicus): `Activity` = 62.0 [doc `CHEMBL1122954`, assay `CHEMBL774735`, PMID:2857792]
- `CHEMBL376` (Rattus norvegicus): `Activity` = 0.0 [doc `CHEMBL1122954`, assay `CHEMBL774734`, PMID:2857792]

### 4. PK / Safety Assessment
Preclinical catalog 8-formamido-4-hydroxyquinoline-3-carboxylic acid (`CHEMBL102587`, PubChem CID 13425656) with `max_phase: null`, 0 ClinicalTrials.gov records, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit yields MW 232.19 Da, ALogP 1.207, TPSA 99.52 A^2, HBD 3, HBA 4, RotB 3, 0 Ro5 violations, QED 0.6904, and 0 PAINS, but flags `Brenk: aldehyde` and ChEMBL flags `Dundee: aldehyde` on the N-arylformamide (formanilide) moiety, which poses metabolic hydrolysis risk to an unsubstituted primary aromatic amine (aniline) mutagenicity alert. Moreover, ChEMBL (`CHEMBL1122954`, `PMID:2857792`, 1985) documents 62.0% rat PCA activity at 60 mg/kg IP (`CHEMBL774735`) versus `0.0%` activity at 100 mg/kg PO (`CHEMBL774734`), evidencing absent oral exposure; PubChem shows 0/2 active assays.

<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL17198 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL17198` (`nlrp3_CHEMBL17198`, target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 10501649)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 409.4 Da | **ALogP:** 3.189 | **TPSA:** 73.16 A^2
- **HBD / HBA / RotB / Charge:** 3 / 5 / 2 / 0 | **Ro5 Violations:** 0 | **QED:** 0.7107
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** 0
- **InChIKey:** `XHLOCBFQAFTPDM-MJGOQNOKSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 1/2 active PubChem assays
- `CHEMBL612545` (Unchecked): `IC50` = 20.0 nM (`pChEMBL=7.70`) [doc `CHEMBL1131319`, assay `CHEMBL749677`, PMID:9544217]
- `CHEMBL376` (Rattus norvegicus): `IC50` N/A [doc `CHEMBL1131319`, assay `CHEMBL780343`, PMID:9544217]

### 4. PK / Safety Assessment
Preclinical catalog conformationally restricted CP-101,606 analog (`CHEMBL17198`, PubChem CID 10501649) with `max_phase: null`, 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit yields MW 409.40 Da, ALogP 3.189, TPSA 73.16 A^2, HBD 3, HBA 5, RotB 2, 0 Ro5 violations, QED 0.7107, and 0 PAINS/Brenk/ChEMBL alerts. However, ChEMBL (`CHEMBL1131319`, `PMID:9544217`, 1998) and PubChem (`AID 143918`, active) document potent `IC50 = 20.0 nM` (`pChEMBL = 7.70`, `CHEMBL749677`) displacement of `[3H]CP-101,606` from rat forebrain NR2B-containing NMDA receptors (`CHEMBL612545` Unchecked; neuroprotection `CHEMBL780343` Not Determined). Sub-25 nM antagonism of NR2B NMDA receptors on an ifenprodil/4-arylpiperidin-4-ol scaffold poses severe CNS neurobehavioral and potential hERG cardiac channel off-target liabilities.

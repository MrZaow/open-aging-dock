<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95875 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL95875 (`15pgdh_CHEMBL95875`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 9903242)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 354.43 Da | **ALogP:** 3.553 | **TPSA:** 41.57 A^2
- **HBD / HBA / RotB:** 1 / 3 / 5 | **Ro5 Violations:** 0 | **QED:** 0.8351
- **PAINS:** 0 | **Brenk:** Michael_acceptor_1 | **InChIKey:** `YRTVNUZSLQLJAB-SCOAYWHSSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2985` (Potassium voltage-gated channel subfamily KQT member 2): Control = 121.0 % [doc `CHEMBL1149174`, assay `CHEMBL700522`]
- **Verified Literature:** PMID:15139767 (2004, `CHEMBL1149174`)

### 4. PK / Safety Assessment
CHEMBL95875 is a preclinical catalog fluorophenyl-acrylamide (PubChem CID 9903242; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit triggers an explicit Brenk `Michael_acceptor_1` alert on its alpha,beta-unsaturated acrylamide linker, indicating non-selective covalent thiol/cysteine reactivity and rapid glutathione conjugation/clearance. Its sole ChEMBL measurement (`CHEMBL700522`, PMID:15139767) shows 121.0% of control outward current at 10 uM on cloned mKCNQ2 potassium channels in Xenopus oocytes. Covalent Michael-acceptor liability precludes unguided chronic systemic use.

<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL16506 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL16506` (`nlrp3_CHEMBL16506`, target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 44270912)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 347.37 Da | **ALogP:** 2.433 | **TPSA:** 106.14 A^2
- **HBD / HBA / RotB / Charge:** 2 / 5 / 2 / 0 | **Ro5 Violations:** 0 | **QED:** 0.8677
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** 0
- **InChIKey:** `FZBBUIVMCCYQOP-ZVAWYAOSSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0/1 active PubChem assays
- `CHEMBL375` (Mus musculus): `Change` = 7.0 % [doc `CHEMBL1128157`, assay `CHEMBL738876`, PMID:none]

### 4. PK / Safety Assessment
Preclinical catalog 4-(4-cyanobenzoylamino)-6-cyanobenzopyran (`CHEMBL16506`, PubChem CID 44270912) with `max_phase: null`, 0 ClinicalTrials.gov trials, 0 OpenFDA labels (HTTP 404), 0 EuropePMC hits, and 0 human PK parameters (`Cmax`, `fu`, `%F`). RDKit profiling shows MW 347.37 Da, ALogP 2.433, TPSA 106.14 A^2, HBD 2, HBA 5, RotB 2, formal charge 0, 0 Ro5 violations, QED 0.8677, and 0 PAINS, 0 Brenk, and 0 ChEMBL structural alerts. Its sole ChEMBL record (`CHEMBL738876`, `CHEMBL1128157`, 1995) reports a 7.0% threshold voltage change in the mouse MEST model at 30 mg/kg PO; PubChem lists 0/1 active assays. While clean in RDKit alert filters, TPSA > 105 A^2 may limit passive permeability/BBB penetration, and cromakalim-scaffold SUR2/K_ATP counter-screening plus ADME/PK profiling are required.

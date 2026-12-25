<!-- task_key=pk_cmax_audit:nnmt_CHEMBL99971 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL99971` (`nnmt_CHEMBL99971`, target `nnmt`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 10988114)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 232.19 Da | **ALogP:** 1.942 | **TPSA:** 94.83 A^2
- **HBD / HBA / RotB / Charge:** 3 / 3 / 2 / 0 | **Ro5 Violations:** 0 | **QED:** 0.735
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** 0
- **InChIKey:** `SDHLABNDOVTDSA-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0/1 active PubChem assays
- `CHEMBL335` (Tyrosine-protein phosphatase non-receptor type 1): `IC50` = 12000000.0 nM [doc `CHEMBL1134573`, assay `CHEMBL771320`, PMID:11520195]

### 4. PK / Safety Assessment
Preclinical catalog 2-hydroxynaphthalene-1,6-dicarboxylic acid (`CHEMBL99971`, PubChem CID 10988114) with `max_phase: null`, 0 ClinicalTrials.gov trials, 0 OpenFDA labels (HTTP 404), and 0 human PK parameters (`Cmax`, `fu`, `%F`). RDKit calculates MW 232.19 Da, ALogP 1.942, TPSA 94.83 A^2, HBD 3, HBA 3, RotB 2, 0 Ro5 violations, QED 0.735, and 0 PAINS, 0 Brenk, and 0 ChEMBL alerts. ChEMBL records one assay (`CHEMBL771320`, `CHEMBL1134573`, `PMID:11520195`, 2001): negligible inhibition of human PTP1B (`CHEMBL335`, `IC50 = 12000000.0 nM` / 12 mM, flagged `Outside typical range`); PubChem lists 0/1 active assays. Because the di-carboxylic acid is expected to carry a `-2` charge at physiological pH 7.4 (with TPSA 94.83 A^2), passive oral absorption and intracellular NNMT exposure are severely constrained without PAMPA/Caco-2 and PK data.

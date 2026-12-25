<!-- task_key=pk_cmax_audit:nnmt_CHEMBL119807 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL119807` (`nnmt_CHEMBL119807`, target `nnmt`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 44343732)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 262.19 Da | **ALogP:** 3.337 | **TPSA:** 57.53 A^2
- **HBD / HBA / RotB / Charge:** 2 / 1 / 4 / 0 | **Ro5 Violations:** 0 | **QED:** 0.818
- **PAINS:** 0 | **Brenk:** phosphor | **ChEMBL Alerts:** Dundee:phosphor, MLSMR:Phosphoric acid
- **InChIKey:** `QNQQQJMWSLEJMX-HYXAFXHYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0 PubChem assays
- `CHEMBL335` (Tyrosine-protein phosphatase non-receptor type 1): `Inhibition` N/A [doc `CHEMBL1134993`, assay `CHEMBL771836`, PMID:12419386]

### 4. PK / Safety Assessment
Preclinical catalog [difluoro-[3-[(Z)-but-1-enyl]phenyl]methyl]phosphonic acid (`CHEMBL119807`, PubChem CID 44343732, synonym `CHEMBL1180278`) with `max_phase: null`, 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit computes MW 262.19 Da, ALogP 3.337, TPSA 57.53 A^2, HBD 2, HBA 1, RotB 4, 0 Ro5 violations, QED 0.818, 0 PAINS, and `Brenk: phosphor` (ChEMBL: `Dundee: phosphor`, `MLSMR: Phosphoric acid`). ChEMBL (`CHEMBL1134993`, `PMID:12419386`, 2002) reports 'No inhibition' of human PTP1B (`CHEMBL335`, `CHEMBL771836`) at 50 uM (`CHEMBL1180278` has 0 activities; PubChem has 0 bioassays). Because the phosphonic acid is ionized (-1/-2) at physiological pH 7.4, passive membrane permeability and oral %F are expected to be very low without prodrug protection or measured PK data.

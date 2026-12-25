<!-- task_key=pk_cmax_audit:nnmt_CHEMBL115785 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL115785` (`nnmt_CHEMBL115785`, target `nnmt`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 44343820)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 268.58 Da | **ALogP:** 3.123 | **TPSA:** 57.53 A^2
- **HBD / HBA / RotB / Charge:** 2 / 1 / 3 / 0 | **Ro5 Violations:** 0 | **QED:** 0.8282
- **PAINS:** 0 | **Brenk:** phosphor | **ChEMBL Alerts:** Dundee:phosphor, MLSMR:alkyl halide, MLSMR:Phosphoric acid
- **InChIKey:** `ANFVDWMOOZQQHK-PLNGDYQASA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0 PubChem assays
- `CHEMBL335` (Tyrosine-protein phosphatase non-receptor type 1): `Inhibition` N/A [doc `CHEMBL1134993`, assay `CHEMBL771836`, PMID:12419386]

### 4. PK / Safety Assessment
Preclinical catalog [[3-[(Z)-2-chloroethenyl]phenyl]-difluoromethyl]phosphonic acid (`CHEMBL115785`, PubChem CID 44343820, synonym `CHEMBL1180168`) with `max_phase: null`, 0 ClinicalTrials.gov records, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit calculates MW 268.58 Da, ALogP 3.123, TPSA 57.53 A^2, HBD 2, HBA 1, RotB 3, 0 Ro5 violations, QED 0.8282, 0 PAINS, and `Brenk: phosphor`. Crucially, ChEMBL flags three structural alerts: `MLSMR: alkyl halide` (from the `(Z)-2-chloroethenyl` vinyl chloride substituent), `Dundee: phosphor`, and `MLSMR: Phosphoric acid`. ChEMBL (`CHEMBL1134993`, `PMID:12419386`, 2002) shows 'No inhibition' of human PTP1B (`CHEMBL335`, `CHEMBL771836`) at 50 uM (`CHEMBL1180168` has 0 activities; PubChem has 0 bioassays). The reactive vinyl-chloride (`alkyl halide`) alert combined with poor phosphonic-acid passive permeability blocks progression.

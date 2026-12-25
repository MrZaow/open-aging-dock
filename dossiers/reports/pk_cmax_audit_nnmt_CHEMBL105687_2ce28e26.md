<!-- task_key=pk_cmax_audit:nnmt_CHEMBL105687 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL105687` (`nnmt_CHEMBL105687`, target `nnmt`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 15707368)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 275.3 Da | **ALogP:** 0.969 | **TPSA:** 86.46 A^2
- **HBD / HBA / RotB / Charge:** 1 / 4 / 5 / 0 | **Ro5 Violations:** 0 | **QED:** 0.6405
- **PAINS:** 0 | **Brenk:** Aliphatic_long_chain | **ChEMBL Alerts:** Dundee:Aliphatic long chain, MLSMR:Ester
- **InChIKey:** `BFCMQPVSEDRDMU-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0/1 active PubChem assays
- `CHEMBL205` (Carbonic anhydrase 2): `IC50` N/A [doc `CHEMBL1125912`, assay `CHEMBL694392`, PMID:1920359]

### 4. PK / Safety Assessment
Preclinical catalog 3-(2-fluoro-4-sulfamoylphenyl)propyl acetate (`CHEMBL105687`, PubChem CID 15707368) with `max_phase: null`, 0 ClinicalTrials.gov trials, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit yields MW 275.30 Da, ALogP 0.969, TPSA 86.46 A^2, HBD 1, HBA 4, RotB 5, 0 Ro5 violations, QED 0.6405, 0 PAINS, `Brenk: Aliphatic_long_chain` (`Dundee: Aliphatic long chain`), and `MLSMR: Ester` (reflecting the labile primary propyl acetate ester). ChEMBL (`CHEMBL1125912`, `PMID:1920359`, 1991) records a single entry on human Carbonic Anhydrase II (`CHEMBL205`, `CHEMBL694392`) with `IC50` marked `Not Determined` (`ND`); PubChem shows 0/1 active assays. Plasma esterase hydrolysis and potential off-target CA I/II binding by the primary arylsulfonamide require in vitro stability, CA counter-screening, and PK testing.

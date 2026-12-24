<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL111309 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL111309` (`CHEMBL111309`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `882800`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `OLKYAFAQLVOQDG-UHFFFAOYSA-N`
- **Descriptors**: `MW = 280.32`, `ALogP = 3.99`, `TPSA = 39.44 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6809`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `cumarine`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Amine oxidase [flavin-containing] A` [Rattus norvegicus]: `IC50 = 691.83 nM` (pChEMBL=6.16) (`CHEMBL1133545, PMID:11123983`)
- `Amine oxidase [flavin-containing] B` [Rattus norvegicus]: `IC50 = 4.365 nM` (pChEMBL=8.36) (`CHEMBL1133545, PMID:11123983`)
- `Amine oxidase [flavin-containing] A` [Rattus norvegicus]: `IC50 = 562.34 nM` (pChEMBL=6.25) (`CHEMBL1133545, PMID:11123983`)
- `Amine oxidase [flavin-containing] B` [Rattus norvegicus]: `IC50 = 3311.31 nM` (pChEMBL=5.48) (`CHEMBL1133545, PMID:11123983`)
- `Acetylcholinesterase` [Electrophorus electricus]: `pKinc = 5.39` (`CHEMBL1134601, PMID:11543689`)
- `Amine oxidase [flavin-containing] A` [Rattus norvegicus]: `IC50 = 691.83 nM` (pChEMBL=6.16) (`CHEMBL1134601, PMID:11543689`)
- `Amine oxidase [flavin-containing] B` [Rattus norvegicus]: `IC50 = 4.365 nM` (pChEMBL=8.36) (`CHEMBL1134601, PMID:11543689`)
- `Amine oxidase [flavin-containing] B` [Homo sapiens]: `IC50 = 1.072 nM` (pChEMBL=8.97) (`CHEMBL1137393, PMID:17034132`)
- `Amine oxidase [flavin-containing] B` [Rattus norvegicus]: `IC50 = 4.365 nM` (pChEMBL=8.36) (`CHEMBL1137393, PMID:17034132`)
- `Acetylcholinesterase` [Homo sapiens]: `IC50 = 3000.0 nM` (pChEMBL=5.52) (`CHEMBL5244208, PMID:29335210`)

**EuropePMC References**:
- `PMID:29335210` (2018): Privileged scaffolds as MAO inhibitors: Retrospect and prospects.
- `PMID:17034132` (2006): Impact of species-dependent differences on screening, design, and development of MAO B inhibitors.
- `PMID:11543689` (2001): Coumarins derivatives as dual inhibitors of acetylcholinesterase and monoamine oxidase.
- `PMID:11123983` (2000): Inhibition of monoamine oxidases by functionalized coumarin derivatives: biological activities, QSARs, and 3D-QSARs.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Ultra-potent inhibition of human MAO-B (`IC50 = 1.072 nM`, `pChEMBL = 8.97`, `CHEMBL1137393`, `PMID:17034132`), rat MAO-B (`IC50 = 4.365 nM`, `PMID:11123983`, `PMID:11543689`), rat MAO-A (`IC50 = 562.34–691.83 nM`), and human AChE (`IC50 = 3000.0 nM`, `CHEMBL5244208`, `PMID:29335210`), plus RDKit Brenk `cumarine` alert, precludes safe chronic exposure.
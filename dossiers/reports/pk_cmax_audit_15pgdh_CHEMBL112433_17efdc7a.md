<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112433 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL112433` (`CHEMBL112433`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `6538741`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `HHYDLEDJMDNGIO-UHFFFAOYSA-N`
- **Descriptors**: `MW = 360.42`, `ALogP = 3.23`, `TPSA = 100.87 A^2`, `HBD = 3`, `HBA = 3`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.6289`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Cyclin-dependent kinase 2/cyclin A` [Homo sapiens]: `IC50 = 4.0 nM` (pChEMBL=8.40) (`CHEMBL1148336, PMID:15189033`)
- `A2780` [Homo sapiens]: `IC50 = 1468.0 nM` (pChEMBL=5.83) (`CHEMBL1148336, PMID:15189033`)

**EuropePMC References**:
- `PMID:15189033` (2004): 3-Aminopyrazole inhibitors of CDK2/cyclin A as antitumor agents. 1. Lead finding.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent human CDK2/cyclin A inhibition (`IC50 = 4.0 nM`, `pChEMBL = 8.40`, `CHEMBL1148336`, `PMID:15189033`) and direct antiproliferative cytotoxicity in human A2780 cells (`IC50 = 1468.0 nM`, `pChEMBL = 5.83`) cause G1/S cell-cycle arrest, directly opposing tissue regeneration and disqualifying chronic dosing.
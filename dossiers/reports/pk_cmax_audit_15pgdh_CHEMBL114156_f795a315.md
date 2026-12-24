<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114156 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL114156` (`CHEMBL114156`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `5331006`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `JNMFNQYJOKDMNT-UHFFFAOYSA-N`
- **Descriptors**: `MW = 361.4`, `ALogP = 3.83`, `TPSA = 95.08 A^2`, `HBD = 3`, `HBA = 3`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.6216`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Cyclin-dependent kinase 2/cyclin A` [Homo sapiens]: `IC50 = 11.0 nM` (pChEMBL=7.96) (`CHEMBL1148336, PMID:15189033`)
- `A2780` [Homo sapiens]: `IC50 > 20000.0 nM` (`CHEMBL1148336, PMID:15189033`)

**EuropePMC References**:
- `PMID:15189033` (2004): 3-Aminopyrazole inhibitors of CDK2/cyclin A as antitumor agents. 1. Lead finding.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent enzymatic inhibition of human CDK2/cyclin A (`IC50 = 11.0 nM`, `pChEMBL = 7.96`, `CHEMBL1148336`, `PMID:15189033`) poses an unacceptable cell-cycle arrest risk for chronic regenerative dosing, while its free carboxylate (`TPSA = 95.08 A^2`) severely limits cellular permeation (`A2780 IC50 > 20000.0 nM`).
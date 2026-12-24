<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114718 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL114718` (`CHEMBL114718`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `5331004`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `ZODJDUZBNLTRCH-UHFFFAOYSA-N`
- **Descriptors**: `MW = 335.38`, `ALogP = 4.27`, `TPSA = 57.78 A^2`, `HBD = 2`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.7312`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Cyclin-dependent kinase 2/cyclin A` [Homo sapiens]: `IC50 = 4.0 nM` (pChEMBL=8.40) (`CHEMBL1148336, PMID:15189033`)
- `A2780` [Homo sapiens]: `IC50 = 182.0 nM` (pChEMBL=6.74) (`CHEMBL1148336, PMID:15189033`)

**EuropePMC References**:
- `PMID:15189033` (2004): 3-Aminopyrazole inhibitors of CDK2/cyclin A as antitumor agents. 1. Lead finding.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent human CDK2/cyclin A inhibition (`IC50 = 4.0 nM`, `pChEMBL = 8.40`, `CHEMBL1148336`, `PMID:15189033`) coupled with strong antiproliferative cytotoxicity in human A2780 cells (`IC50 = 182.0 nM`, `pChEMBL = 6.74`) blocks cell-cycle progression and precludes safe chronic administration.
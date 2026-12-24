<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL111453 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL111453` (`CHEMBL111453`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `44339272`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `GGEFSRKFXAJIQL-UHFFFAOYSA-N`
- **Descriptors**: `MW = 366.44`, `ALogP = 4.24`, `TPSA = 46.34 A^2`, `HBD = 0`, `HBA = 4`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.812`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `Ki = 1.738 nM` (pChEMBL=8.76) (`CHEMBL1133626, PMID:10966742`)

**EuropePMC References**:
- `PMID:10966742` (2000): GRid-INdependent descriptors (GRIND): a novel class of alignment-independent three-dimensional molecular descriptors.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Single-digit nanomolar 5-HT2A receptor affinity (`Ki = 1.738 nM`, `pChEMBL = 8.76`, `Rattus norvegicus`, `CHEMBL1133626`, `PMID:10966742`) on a risperidone-like 6-fluorobenzisoxazolyl-piperidine scaffold with low TPSA (`46.34 A^2`) and high lipophilicity (`ALogP = 4.24`) carries unacceptable CNS sedation and orthostatic hypotension risks for chronic dosing.
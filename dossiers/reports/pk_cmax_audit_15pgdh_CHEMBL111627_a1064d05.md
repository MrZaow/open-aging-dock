<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL111627 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL111627` (`CHEMBL111627`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `44339410`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `ORQWPBKZZWESRN-UHFFFAOYSA-N`
- **Descriptors**: `MW = 353.44`, `ALogP = 3.81`, `TPSA = 37.38 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.7556`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `Ki = 7.079 nM` (pChEMBL=8.15) (`CHEMBL1133626, PMID:10966742`)

**EuropePMC References**:
- `PMID:10966742` (2000): GRid-INdependent descriptors (GRIND): a novel class of alignment-independent three-dimensional molecular descriptors.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Low-nanomolar 5-HT2A receptor binding (`Ki = 7.079 nM`, `pChEMBL = 8.15`, `Rattus norvegicus`, `CHEMBL1133626`, `PMID:10966742`) on a ketanserin-like 4-fluorobenzoylpiperidine scaffold (`TPSA = 37.38 A^2`, `ALogP = 3.81`) drives potent CNS serotonergic antagonism at any pharmacologically active exposure.
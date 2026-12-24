<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL110627 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL110627` (`CHEMBL110627`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `10090964`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `QRNKSUZCQSSQTL-UHFFFAOYSA-N`
- **Descriptors**: `MW = 376.54`, `ALogP = 5.16`, `TPSA = 23.55 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 7`, `Ro5 violations = 1`, `QED = 0.6236`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Acetylcholinesterase` [Rattus norvegicus]: `IC50 = 28.0 nM` (pChEMBL=7.55) (`CHEMBL1127728, PMID:7932538`)

**EuropePMC References**:
- `PMID:7932538` (1994): Docking analysis of a series of benzylamino acetylcholinesterase inhibitors with a phthalimide, benzoyl, or indanone moiety.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent nanomolar acetylcholinesterase (AChE) inhibition (`IC50 = 28.0 nM`, `pChEMBL = 7.55`, `Rattus norvegicus`, `CHEMBL1127728`, `PMID:7932538`) combined with high lipophilicity (`ALogP = 5.16`, `TPSA = 23.55 A^2`) indicates strong CNS penetration and acute cholinergic toxicity risk well below any plausible chronic 15-PGDH therapeutic window.
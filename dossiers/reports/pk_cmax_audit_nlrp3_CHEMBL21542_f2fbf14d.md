<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21542 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL21542 (`CHEMBL21542`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C23H27N3O` / `FORPKLDBZUGGFF-UHFFFAOYSA-N`
- **Descriptors**: `MW = 361.49 Da`, `ALogP = 4.34`, `TPSA = 37.39 A^2`, `HBD = 1`, `HBA = 4`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.6627`
- **Structural Alerts**: PAINS: None; BRENK: Aliphatic_long_chain; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Reverses CpG-ODN immunostimulation in murine WEHI 231 B-cell lymphoma cells with `EC50 = 50.12 nM` (`pChEMBL: 7.30`) in both `CHEMBL881111` (`CHEMBL1136744`, `PMID:12646034`) and `CHEMBL919186` (`CHEMBL1144506`, `PMID:17049254`).
- **PK / Safety Rationale**: Potent sub-100 nM immunomodulatory / B-cell activity (`EC50 = 50.12 nM`) plus RDKit BRENK `Aliphatic_long_chain` structural alert create an unacceptable off-target immunosuppressive and chronic safety block without human PK characterization.

### 4. Verified Sources
- ChEMBL `CHEMBL21542` (`CHEMBL1136744`, `CHEMBL1144506`); PubChem CID `10893784`; EuropePMC `PMID:12646034`, `PMID:17049254`.
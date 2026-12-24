<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112413 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL112413` (`CHEMBL112413`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `44340881`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `YRTVIZSNPPJZLP-MDWZMJQESA-N`
- **Descriptors**: `MW = 320.48`, `ALogP = 4.3`, `TPSA = 6.48 A^2`, `HBD = 0`, `HBA = 2`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.783`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Sigma non-opioid intracellular receptor 1` [Homo sapiens]: `Ki = 2.6 nM` (pChEMBL=8.59) (`CHEMBL1127992, DOI:10.1016/S0960-894X(01)80138-4`)
- `D(2) dopamine receptor` [Homo sapiens]: `IC50 > 10000.0 nM` (`CHEMBL1127992, DOI:10.1016/S0960-894X(01)80138-4`)
- `Serotonin 2 (5-HT2) receptor` [Homo sapiens]: `Ki = 840.0 nM` (pChEMBL=6.08) (`CHEMBL1127992, DOI:10.1016/S0960-894X(01)80138-4`)

**EuropePMC References**:
- No indexed EuropePMC abstract returned for `CHEMBL1127992` (DOI `10.1016/S0960-894X(01)80138-4`).

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent nanomolar sigma receptor affinity (`Ki = 2.6 nM`, `pChEMBL = 8.59`, `[3H](+)-SKF-10047` displacement, `CHEMBL1127992`, DOI `10.1016/S0960-894X(01)80138-4`) and moderate 5-HT2 affinity (`Ki = 840.0 nM`, `pChEMBL = 6.08`) with minimal polar surface area (`TPSA = 6.48 A^2`) create high CNS off-target exposure.
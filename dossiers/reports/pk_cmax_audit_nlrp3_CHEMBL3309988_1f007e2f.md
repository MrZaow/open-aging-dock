<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3309988 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL3309988 (`CHEMBL3309988`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C17H12FN5O2` / `KSNWJWORHKIJDQ-UHFFFAOYSA-N`
- **Descriptors**: `MW = 337.31 Da`, `ALogP = 2.32`, `TPSA = 87.56 A^2`, `HBD = 1`, `HBA = 6`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.6039`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Human Hsp90-beta inhibition `Ki = 690.0 nM` (`pChEMBL: 6.16`, `CHEMBL3381049`), human A2780 ovarian cancer antiproliferative cytotoxicity `IC50 = 5047.0 nM` (`pChEMBL: 5.30`, `CHEMBL3381044`), and pH 7 thermodynamic solubility `76000.0 nM` (`CHEMBL3381046`, `CHEMBL3352169`, `PMID:24980703`).
- **PK / Safety Rationale**: Sub-micromolar Hsp90-beta chaperone inhibition (`Ki = 690.0 nM`) and cellular cytotoxicity (`IC50 = 5047.0 nM`) disrupt global proteostasis and preclude chronic safe dosing.

### 4. Verified Sources
- ChEMBL `CHEMBL3309988` (`CHEMBL3352169`); PubChem CID `51036893` (`BDBM50048355`); EuropePMC `PMID:24980703`.
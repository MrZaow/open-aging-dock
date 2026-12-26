<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL29751 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL29751 (`CHEMBL29751`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C21H19F3N4O` / `QLOJSDFOYLGRGV-UHFFFAOYSA-N`
- **Descriptors**: `MW = 400.4 Da`, `ALogP = 4.04`, `TPSA = 57.26 A^2`, `HBD = 2`, `HBA = 4`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6968`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Peripheral sympatholytic hypotensive activity in conscious *Rattus norvegicus* (`Activity = -22.0 mmHg` at 24 h and `-15.0 mmHg` at 4 h post `50 mg/Kg` PO in `CHEMBL766431` / `CHEMBL770771`; `-7.0` to `-8.0 mmHg` at `10 mg/Kg` PO); mouse acute toxicity `LD50 = 1778.0 mg.kg-1` (`CHEMBL726050`), clinical signs at `100.0 mg.kg-1` (`CHEMBL716030`), and unacceptable signs at `1000.0 mg.kg-1` (`CHEMBL716033`, `CHEMBL1123201`, `PMID:3941407`).
- **PK / Safety Rationale**: Acute oral cardiovascular blood-pressure lowering (`-22.0 mmHg`) and mouse toxicity signs at `100 mg/kg` preclude safe chronic systemic NLRP3 administration.

### 4. Verified Sources
- ChEMBL `CHEMBL29751` (`CHEMBL1123201`); PubChem CID `3055243` (`72141-43-6`); EuropePMC `PMID:3941407`.
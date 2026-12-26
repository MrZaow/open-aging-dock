<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4299885 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL4299885 (`CHEMBL4299885`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C23H23F3N2` / `CANQNTHVLCZCLU-APWZRJJASA-N`
- **Descriptors**: `MW = 384.45 Da`, `ALogP = 5.79`, `TPSA = 15.27 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 4`, `Ro5 violations = 1`, `QED = 0.6126`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Active parent of `CHEMBL4127153` (`CHEMBL4118154`, `PMID:29724589`): CaSR agonism in rat parathyroid cells (`IC50 = 13.1 nM` PTH inhibition) and human CaSR-CHO (`EC50 = 450.0 nM`); strong `CYP2D6` inhibition (`85.1 %` at `0.1 uM`, `87.5 %` at `1 uM`); rapid microsomal clearance (`HLM CL = 171.0 mL.min-1.g-1`, `RLM CL = 370.0 mL.min-1.g-1`).
- **PK / Safety Rationale**: Endocrine CaSR/PTH/calcemia disruption (`13.1 nM`), severe `CYP2D6` DDI risk (`85.1 %` at `0.1 uM`), high HLM clearance (`171.0 mL.min-1.g-1`), and 1 Ro5 violation (`ALogP = 5.79`, TPSA `15.27` A^2) preclude safe chronic exposure.

### 4. Verified Sources
- ChEMBL `CHEMBL4299885` / salt `CHEMBL4127153` (`CHEMBL4118154`); PubChem CID `145946247` (`BDBM50272595`); EuropePMC `PMID:29724589`.
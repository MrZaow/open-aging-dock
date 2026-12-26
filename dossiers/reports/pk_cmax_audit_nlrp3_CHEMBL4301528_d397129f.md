<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4301528 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL4301528 (`CHEMBL4301528`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C23H23F3N2` / `CANQNTHVLCZCLU-VQIMIIECSA-N`
- **Descriptors**: `MW = 384.45 Da`, `ALogP = 5.79`, `TPSA = 15.27 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 4`, `Ro5 violations = 1`, `QED = 0.6126`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Active parent of `CHEMBL4125688` (`CHEMBL4118154`, `PMID:29724589`): CaSR agonism in rat parathyroid cells (`IC50 = 9.7 nM` PTH inhibition) and human CaSR-CHO (`EC50 = 430.0 nM`); `CYP2D6` inhibition (`60.0 %` at `1 uM`, `3.0 %` at `0.1 uM`); extreme microsomal clearance (`HLM CL = 421.0 mL.min-1.g-1`, `RLM CL = 302.0 mL.min-1.g-1`).
- **PK / Safety Rationale**: Potent endocrine CaSR/PTH/calcium dysregulation (`9.7 nM`), `CYP2D6` inhibition, excessive HLM clearance (`421.0 mL.min-1.g-1`), and 1 Ro5 violation (`ALogP = 5.79`, TPSA `15.27` A^2) block both exposure sustainability and safety.

### 4. Verified Sources
- ChEMBL `CHEMBL4301528` / salt `CHEMBL4125688` (`CHEMBL4118154`); PubChem CID `145947114` (`BDBM50272608`); EuropePMC `PMID:29724589`.
<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4435998 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL4435998 (`CHEMBL4435998`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C25H25N2O3+` / `SGZJYEYHKJSDGN-UHFFFAOYSA-O`
- **Descriptors**: `MW = 401.49 Da`, `ALogP = 5.14`, `TPSA = 46.49 A^2`, `HBD = 1`, `HBA = 3`, `RotB = 4`, `Ro5 violations = 1`, `QED = 0.6161`
- **Structural Alerts**: PAINS: None; BRENK: quaternary_nitrogen_1; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Human HeLa cell cytotoxicity `IC50 = 920.0 nM` (`pChEMBL: 6.04`, 24 h MTT assay, `CHEMBL4338742`, `CHEMBL4334538`, `PMID:31938458`), reported to localize to mitochondria, perturb Bcl-2/Bcl-xl and Bax, generate ROS, and induce apoptosis.
- **PK / Safety Rationale**: Sub-micromolar mitochondrial-damage cytotoxicity (`IC50 = 920.0 nM`), permanent cationic indolium charge (RDKit BRENK `quaternary_nitrogen_1`), and 1 Ro5 violation (`ALogP = 5.14`) create a strict safety and poor oral-PK block.

### 4. Verified Sources
- ChEMBL `CHEMBL4435998` / `CHEMBL4597215` (`CHEMBL4334538`); PubChem CID `155511523`; EuropePMC `PMID:31938458`.
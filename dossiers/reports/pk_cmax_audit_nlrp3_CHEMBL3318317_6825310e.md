<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3318317 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL3318317 (`CHEMBL3318317`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C23H24FN3O2` / `VMQZFDPAEMQAQV-QGZVFWFLSA-N`
- **Descriptors**: `MW = 393.46 Da`, `ALogP = 3.95`, `TPSA = 65.2 A^2`, `HBD = 2`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.6893`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Human monoglyceride lipase (`MAGL`) inhibition `IC50 = 39.0 nM` (`pChEMBL: 7.41`, `CHEMBL3377010`, residual activity `78.05 %` at 10 nM and `42.51 %` at 100 nM in `CHEMBL3377539`/`CHEMBL3377540`). Note: ChEMBL `CHEMBL3377011` (`Fa = 100.0 %`) is an *in silico* ADME parameter from the virtual-screening study `CHEMBL3352148` (`PMID:25011912`), not clinical human PK.
- **PK / Safety Rationale**: Potent `39.0 nM` MAGL blockade perturbs CNS 2-AG endocannabinoid tone and arachidonic acid/eicosanoid signaling, creating a major off-target/mechanistic safety block.

### 4. Verified Sources
- ChEMBL `CHEMBL3318317` (`CHEMBL3352148`); PubChem CID `25561014` (`BDBM50049457`); EuropePMC `PMID:25011912`.
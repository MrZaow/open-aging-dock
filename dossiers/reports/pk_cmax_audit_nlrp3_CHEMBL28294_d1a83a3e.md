<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL28294 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL28294 (`CHEMBL28294`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C20H14F3N3O4` / `MRHRSZKSCAAXNV-UHFFFAOYSA-N`
- **Descriptors**: `MW = 417.34 Da`, `ALogP = 2.67`, `TPSA = 92.5 A^2`, `HBD = 1`, `HBA = 5`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.7046`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: 15 antibacterial MIC records (`CHEMBL1125434`, `PMID:1573632`), including `Staphylococcus aureus` `MIC = 0.05 ug.mL-1` (`CHEMBL804630`) and `0.1 ug.mL-1` (`CHEMBL805070`, `CHEMBL805068`, `CHEMBL806912`), `S. epidermidis` `MIC = 0.2 ug.mL-1` (`CHEMBL806914`), and `E. coli` / `K. pneumoniae` `MIC = 0.39 ug.mL-1`.
- **PK / Safety Rationale**: Potent broad-spectrum fluoroquinolone antibacterial activity (`MIC = 0.05 ug.mL-1`) causes microbiome disruption, antimicrobial resistance selection, and fluoroquinolone class toxicities under chronic dosing.

### 4. Verified Sources
- ChEMBL `CHEMBL28294` (`CHEMBL1125434`); PubChem CID `15165045`; EuropePMC `PMID:1573632`.
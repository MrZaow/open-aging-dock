<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL31994 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL31994 (`CHEMBL31994`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C22H18F3N3O4` / `IPHPAMMGXDZTLF-UHFFFAOYSA-N`
- **Descriptors**: `MW = 445.4 Da`, `ALogP = 3.71`, `TPSA = 84.13 A^2`, `HBD = 1`, `HBA = 5`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.6194`
- **Structural Alerts**: PAINS: None; BRENK: imine_1, Oxygen-nitrogen_single_bond; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: 17 antibacterial records (`CHEMBL1125434`, `PMID:1573632`), including `Staphylococcus aureus` `MIC = 0.05 ug.mL-1` (`CHEMBL804630`, `CHEMBL806912`), `S. epidermidis` `MIC = 0.1 ug.mL-1` (`CHEMBL806914`), `E. coli` `MIC = 0.2 ug.mL-1`, and mouse infection `ED50 > 12.0 mg.kg-1` PO / `> 8.0 mg.kg-1` SC.
- **PK / Safety Rationale**: Potent bactericidal fluoroquinolone (`MIC = 0.05 ug.mL-1`) combined with RDKit BRENK alerts (`imine_1`, `Oxygen-nitrogen_single_bond`) presents reactive-group and microbiome/class toxicity blocks.

### 4. Verified Sources
- ChEMBL `CHEMBL31994` (`CHEMBL1125434`); PubChem CID `15165050`; EuropePMC `PMID:1573632`.
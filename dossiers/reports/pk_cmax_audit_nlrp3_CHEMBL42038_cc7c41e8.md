<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL42038 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL42038 (`CHEMBL42038`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C26H25N3O5` / `JKMXNZYZNVMRDB-GHZUAHJPSA-N`
- **Descriptors**: `MW = 459.5 Da`, `ALogP = 2.63`, `TPSA = 101.73 A^2`, `HBD = 1`, `HBA = 6`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6045`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Sub-micromolar human tumor cell line antiproliferative cytotoxicity in `CHEMBL1131745` (`PMID:10397491`): `ACHN` `GI50 = 210.0 nM` (`CHEMBL623592`), `HOP-62` `290.0 nM` (`CHEMBL690711`), `UACC-62` `410.0 nM` (`CHEMBL817610`), `DU-145` `450.0 nM` (`CHEMBL669285`), `OVCAR-8` `760.0 nM` (`CHEMBL753980`), and MDR `NCI/ADR-RES` `790.0 nM` (`CHEMBL710211`).
- **PK / Safety Rationale**: Broad sub-micromolar cellular cytotoxicity (`GI50 = 210.0-790.0 nM`) across six tissue lineages is diagnostic of a genotoxic/cytotoxic camptothecin topoisomerase I poison.

### 4. Verified Sources
- ChEMBL `CHEMBL42038` (`CHEMBL1131745`); PubChem CID `15489226`; EuropePMC `PMID:10397491`.
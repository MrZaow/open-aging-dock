<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4116141 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL4116141 (`CHEMBL4116141`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C21H23FN4O2` / `YELPRJIQGDXTPS-YBEGLDIGSA-N`
- **Descriptors**: `MW = 382.44 Da`, `ALogP = 3.2`, `TPSA = 86.02 A^2`, `HBD = 4`, `HBA = 3`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6152`
- **Structural Alerts**: PAINS: None; BRENK: Michael_acceptor_1; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: `CHEMBL4116141` has 0 direct ChEMBL bioactivities, but its HCl salt `CHEMBL4096046` (100% Tanimoto match, compound 10a in `CHEMBL4007390`, `PMID:28038328`) shows potent antiproliferative cytotoxicity against human FLT3-ITD MV4-11 leukemia cells (`IC50 = 14.7 nM`, 72 h MTS).
- **PK / Safety Rationale**: Potent `14.7 nM` multi-RTK/FLT3 cytotoxic kinase activity (`CHEMBL4096046`) plus RDKit BRENK `Michael_acceptor_1` reactive alert on the exocyclic oxindole enone block chronic NLRP3 dosing.

### 4. Verified Sources
- ChEMBL `CHEMBL4116141`, HCl salt `CHEMBL4096046` (`CHEMBL4007390`); PubChem CID `124098493` (`SCHEMBL18269509`); EuropePMC `PMID:28038328`.
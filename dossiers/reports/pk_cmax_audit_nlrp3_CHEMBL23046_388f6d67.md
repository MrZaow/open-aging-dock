<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL23046 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL23046 (`CHEMBL23046`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C27H31N3O` / `YCWXYUACPTXUEC-PXDATVDWSA-N`
- **Descriptors**: `MW = 413.57 Da`, `ALogP = 4.52`, `TPSA = 39.34 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.6454`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: `Activity = 25.0 %` LSD-like discriminative stimulus substitution in *Rattus norvegicus* at `0.742 uM/kg` (`CHEMBL777042`, `CHEMBL1123035`, `PMID:4032428`).
- **PK / Safety Rationale**: Ergoline/lysergamide (N(6)-alkyl norlysergic acid diethylamide) scaffold with CNS-penetrant TPSA (`39.34` A^2) and ALogP (`4.52`) carries severe 5-HT receptor CNS/hallucinogenic and ergoline off-target toxicity risks, blocking systemic NLRP3 development.

### 4. Verified Sources
- ChEMBL `CHEMBL23046` (`CHEMBL1123035`); PubChem CID `44457779`; EuropePMC `PMID:4032428`.
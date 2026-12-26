<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL36383 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL36383 (`CHEMBL36383`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C23H24N2O5` / `NCAKHTZAZFEUOI-UHFFFAOYSA-N`
- **Descriptors**: `MW = 408.45 Da`, `ALogP = 4.55`, `TPSA = 94.57 A^2`, `HBD = 1`, `HBA = 6`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.6657`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: In vivo glucose normalization in *Mus musculus* (`91.0 %` in `CHEMBL722076` and `64.0 %` in `CHEMBL722075` relative to ciglitazone at `50 mg/kg`, `CHEMBL1125685`, `PMID:2033578`).
- **PK / Safety Rationale**: 2,4-oxazolidinedione glitazone-class insulin sensitizer carrying PPARgamma-axis class risks (hepatotoxicity, fluid retention/edema) and indirect metabolic/PPARgamma confounding of NLRP3 readouts.

### 4. Verified Sources
- ChEMBL `CHEMBL36383` (`CHEMBL1125685`); PubChem CID `14913675`; EuropePMC `PMID:2033578`.
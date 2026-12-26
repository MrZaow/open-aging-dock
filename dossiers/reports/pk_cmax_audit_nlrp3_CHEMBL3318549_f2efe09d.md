<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3318549 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL3318549 (`CHEMBL3318549`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C22H19F3N4O` / `WNYOKIADMYAOIR-UHFFFAOYSA-N`
- **Descriptors**: `MW = 412.42 Da`, `ALogP = 4.12`, `TPSA = 49.33 A^2`, `HBD = 0`, `HBA = 4`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6494`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Human sodium-dependent proline transporter (`SLC6A7` / PROT) inhibition `IC50 = 71.0 nM` (`pChEMBL: 7.15`, `CHEMBL3370229`, COS1 cells, `CHEMBL3352673`, `PMID:25037917`).
- **PK / Safety Rationale**: Potent `71.0 nM` inhibition of a neuronal SLC6-family neurotransmitter transporter combined with CNS-favorable TPSA (`49.33` A^2, 0 HBD) introduces unacceptable CNS neurotransmission and SLC6 monoamine transporter cross-reactivity liabilities.

### 4. Verified Sources
- ChEMBL `CHEMBL3318549` (`CHEMBL3352673`); PubChem CID `15950720`; EuropePMC `PMID:25037917`.
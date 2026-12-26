<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3309443 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL3309443 (`CHEMBL3309443`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C20H16F3N3O2S` / `AIVQANJIFCWFLZ-UHFFFAOYSA-N`
- **Descriptors**: `MW = 419.43 Da`, `ALogP = 4.36`, `TPSA = 75.76 A^2`, `HBD = 1`, `HBA = 4`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6856`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Selective COX-2 inhibition (`IC50 = 100.0 nM`, `pChEMBL: 7.00`, `CHEMBL3363266`) vs COX-1 (`IC50 = 17010.0 nM`, `pChEMBL: 4.77`, `CHEMBL3363265`, selectivity ratio `170.0` in `CHEMBL3363267`), plus B-Raf V600E `IC50 = 8230.0 nM` (`CHEMBL3363268`), WM266.4 `GI50 = 8910.0 nM` (`CHEMBL3363270`), and HeLa `GI50 = 29470.0 nM` (`CHEMBL3363269`, `CHEMBL3352811`, `PMID:24934992`).
- **PK / Safety Rationale**: Potent `100.0 nM` selective COX-2 inhibition carries severe coxib prothrombotic, cardiovascular, and renal liabilities incompatible with chronic aging/NLRP3 therapy.

### 4. Verified Sources
- ChEMBL `CHEMBL3309443` (`CHEMBL3352811`); PubChem CID `118705847` (`BDBM50045715`); EuropePMC `PMID:24934992`.
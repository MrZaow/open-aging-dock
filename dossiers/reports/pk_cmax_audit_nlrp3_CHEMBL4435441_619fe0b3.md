<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4435441 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL4435441 -> NLRP3 (`nlrp3_CHEMBL4435441`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical 1-(5-isoquinolinesulfonyl)piperazine (`CHEMBL4435441`, PubChem `CID 155511298`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL4435441`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 406.47`, `ALogP 2.25`, **`TPSA 94.37 A^2`**, `HBD 0`, `HBA 5`, `RotB 3`, `0` Ro5 violations, `QED 0.6649`, **`PAINS 0`**, **`Brenk 0`**. `TPSA > 90 A^2` disfavors passive BBB permeation.

## 2. ChEMBL Bioactivities and Literature Context
- **Bacterial IMPDH Activity (`CHEMBL4393693`, `PMID:31055147`)**: Tested as an *M. tuberculosis* H37Rv `IMPDH` (`GuaB2`) inhibitor (`IC50 = 8,600.0 nM`, `pChEMBL = 5.07`, `assay CHEMBL4395370`), with weak whole-cell antimycobacterial **`MIC90 = 25,000.0 nM`** (`WT H37Rv`) and **`50,000.0 nM`** (`GuaB2 Y487C` mutant).
- **NLRP3 & Off-Target Notes**: Zero experimental `NLRP3` bioactivity (`docking -9.588 kcal/mol`) and zero human kinase/hERG assays in ChEMBL, though the 5-isoquinolinesulfonylpiperazine core warrants future human ROCK/PKA counter-screening.

## 3. Audit Conclusion
- **Conclusion**: Preclinical catalog status with zero human PK (`Cmax`/`%F`/`fu`), `TPSA 94.37 A^2`, micromolar bacterial IMPDH activity (`8.6 uM`), and unvalidated `NLRP3` potency yields `PK_LOW_EXPOSURE`.
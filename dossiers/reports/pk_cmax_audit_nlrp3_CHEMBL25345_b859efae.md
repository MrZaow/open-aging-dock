<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL25345 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL25345 -> NLRP3 (`nlrp3_CHEMBL25345`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical piperidinylpyrimidine (`CHEMBL25345`, PubChem `CID 10173681`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for its InChIKey, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 446.51`, `ALogP 3.41`, **`TPSA 99.80 A^2`**, `HBD 1`, `HBA 7`, `RotB 5`, `0` Ro5 violations, `QED 0.6411`, **`PAINS 0`**, **`Brenk 0`**. Elevated `TPSA > 90 A^2` disfavors passive BBB penetration.

## 2. ChEMBL Bioactivities and Cytotoxicity Check
- **Anti-TNF-alpha & HIV-1 LTR Activity (`CHEMBL1133194` / `PMID:10890155`; `CHEMBL1142540` / `PMID:18926711`)**: Inhibits LPS-stimulated **TNF-alpha production** in mouse macrophages (`IC50 = 600.0 nM`, `pChEMBL = 6.22`, `assays CHEMBL748408`, `CHEMBL1033231`) and human **PBMC (`IC50 = 1,900.0 nM`, `pChEMBL = 5.72`, `assay CHEMBL1033234`)**, plus HIV-1 LTR CAT activation in human Jurkat cells (`PMA IC50 = 600.0 nM`, `86.0%` at `5 uM`; `Tat IC50 = 4,000.0 nM`).
- **NLRP3 & Safety**: Explicitly scored **`Not toxic`** in human Jurkat cytotoxicity screening (`assay CHEMBL1033235`), with zero `NLRP3`-specific assay data (`docking -9.327 kcal/mol`) and zero PAINS/Brenk alerts.

## 3. Audit Conclusion
- **Conclusion**: Preclinical catalog status with zero human PK (`Cmax`/`%F`/`fu`), `TPSA 99.80 A^2`, sub-micromolar/micromolar TNF-a/LTR cellular activity without Jurkat toxicity, and unvalidated `NLRP3` potency establishes `PK_LOW_EXPOSURE`.
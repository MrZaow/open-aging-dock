<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL12139 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL12139 -> NLRP3 (`nlrp3_CHEMBL12139`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical catalog 6-sulfonylchromene (`CHEMBL12139`, PubChem `CID 10983258`, `BDBM50474015`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` studies on ClinicalTrials.gov, `0` EuropePMC hits for `CHEMBL12139`/`BDBM50474015`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF exposure data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 451.50`, `ALogP 3.42`, **`TPSA 106.50 A^2`**, `HBD 2`, `HBA 5` (ChEMBL HBA `6`), `RotB 4`, `0` Ro5 violations, `QED 0.6322`, **`PAINS 0`**, **`Brenk 0`**. Elevated `TPSA > 90 A^2` disfavors passive CNS permeation.

## 2. ChEMBL Bioactivities and Off-Target Pharmacology
- **K(ATP)-Channel Opener Activity (`CHEMBL1135733`, `PMID:11855989`)**: Binds rat heart myocyte **SUR2A (`ABCC9`, `CHEMBL3244`)** with `pKD = 5.5` (`assay CHEMBL883640`; `~3,162 nM`) and relaxes KCl-precontracted rat aortic rings with **`EC50 = 1,412.54 nM` (`Emax = 90.8%`, `pChEMBL = 5.85`)** and carbachol-precontracted rat tracheal strips with **`EC50 = 10,000.0 nM` (`Emax = 99.5%`, `pChEMBL = 5.00`)** (`Delta pEC50 = 0.85`).
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.674 kcal/mol` only). Vasodilatory K(ATP) channel opening imposes hypotension/cardiovascular off-target risk upon systemic escalation.

## 3. Audit Conclusion
- **Conclusion**: Preclinical catalog status with zero human PK (`Cmax`/`%F`/`fu`), `TPSA 106.50 A^2`, `1,412.54 nM` aortic vasorelaxation, and unvalidated `NLRP3` potency establishes `PK_LOW_EXPOSURE`.
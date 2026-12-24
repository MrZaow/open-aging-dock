<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL31986 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL31986 -> NLRP3 (`nlrp3_CHEMBL31986`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical thiazole-piperidine benzoxazinone (`CHEMBL31986`, PubChem `CID 44278983`, `BDBM50219728`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL31986`/`BDBM50219728`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 434.52`, `ALogP 4.27`, `TPSA 75.63 A^2`, `HBD 0`, `HBA 6`, `RotB 3`, `0` Ro5 violations, `QED 0.6152`, **`PAINS 0`**, **`Brenk 0`**.

## 2. ChEMBL Bioactivities and Off-Target Pharmacology
- **Oxytocin Receptor Potency (`CHEMBL1135944`, `PMID:11992786`)**: Displaces `[3H]oxytocin` from the human **Oxytocin receptor (`CHEMBL2049`)** with **`Ki = 125.89 nM`** (`pChEMBL = 6.90`, `assay CHEMBL761409`).
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.5 kcal/mol`), zero cytotoxicity or hERG records, and no PAINS/Brenk structural alerts, though `125.9 nM` endocrine/neurohypophyseal `OXTR` antagonism caps unbound exposure.

## 3. Audit Conclusion
- **Conclusion**: Preclinical status with zero human PK (`Cmax`/`%F`/`fu`), `125.89 nM` human `OXTR` off-target saturation, and unvalidated `NLRP3` potency establishes `PK_LOW_EXPOSURE`.
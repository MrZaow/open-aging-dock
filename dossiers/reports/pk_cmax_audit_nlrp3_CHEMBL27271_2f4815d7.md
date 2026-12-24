<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL27271 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL27271 -> NLRP3 (`nlrp3_CHEMBL27271`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical catalog 1-oxa-3,8-diazaspiro[4.5]decan-2-one (`CHEMBL27271`, PubChem `CID 13016646`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL27271`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF exposure data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 424.50`, `ALogP 2.37` (measured ChEMBL `LogD = 2.41` at pH 7.4, `assay CHEMBL877622`), `TPSA 80.26 A^2`, `HBD 2`, `HBA 6`, `RotB 5`, `0` Ro5 violations, `QED 0.7673`, **`PAINS 0`**, **`Brenk 0`**.

## 2. ChEMBL Bioactivities and Literature Context
- **In Vivo Rat Screening (`CHEMBL1121744`, `PMID:7310808`)**: Evaluated in spontaneously hypertensive rats (`SHR`) at `50 mg/kg PO` across `1 h`, `2 h`, `3 h`, and `4 h` (`assays CHEMBL840559`, `CHEMBL787746`, `CHEMBL783579`, `CHEMBL878960`); all four ChEMBL records show systolic blood pressure fall as **`Not significant`**. While `PMID:7310808` describes active analogues (`8`, `29`) in the broader series as alpha-adrenergic antagonists carrying orthostatic hypotension liability, `CHEMBL27271` itself lacked significant antihypertensive activity at `50 mg/kg PO`.
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.655 kcal/mol`), zero hERG/cytotoxicity records, and `0` PAINS/Brenk alerts.

## 3. Audit Conclusion
- **Conclusion**: Clean preclinical scaffold lacking any human PK (`Cmax`/`%F`/`fu`), active oral in vivo efficacy, or `NLRP3` bioactivity yields `PK_LOW_EXPOSURE`.
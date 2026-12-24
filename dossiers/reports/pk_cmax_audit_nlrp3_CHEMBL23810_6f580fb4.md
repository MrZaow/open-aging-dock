<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL23810 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL23810 -> NLRP3 (`nlrp3_CHEMBL23810`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical oxazolo[5,4-b]pyridin-2-one (`CHEMBL23810`, PubChem `CID 9977805`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL23810`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 392.38`, `ALogP 2.83`, `TPSA 54.51 A^2`, `HBD 0`, `HBA 5` (ChEMBL HBA `6`), `RotB 4`, `0` Ro5 violations, `QED 0.6836`, **`PAINS 0`**, **`Brenk 0`**.

## 2. ChEMBL Bioactivities and Literature Context
- **Rodent Analgesic Screening (`CHEMBL1128726`, `PMID:7731014`)**: Tested orally at `50 mg/kg PO` in mouse phenylquinone writhing (`10.0%` inhibition, activity ratio `0.1` vs aspirin; `assays CHEMBL723016`, `CHEMBL839846`) and rat acetic acid writhing (`11.0%` inhibition, activity ratio `0.2` vs aspirin; `assays CHEMBL790419`, `CHEMBL778815`), showing minimal oral efficacy.
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.492 kcal/mol`), zero hERG/cytotoxicity records, and zero PAINS/Brenk alerts.

## 3. Audit Conclusion
- **Conclusion**: Preclinical catalog status with zero human PK (`Cmax`/`%F`/`fu`), minimal oral rodent activity (`10–11%` at `50 mg/kg PO`), and zero `NLRP3` bioactivity establishes `PK_LOW_EXPOSURE`.
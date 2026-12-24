<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL15005 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL15005 -> NLRP3 (`nlrp3_CHEMBL15005`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical 3-aryl-2-pyridone (`CHEMBL15005`, PubChem `CID 10224456`, `BDBM50125440`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL15005`/`BDBM50125440`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 428.45`, `ALogP 4.46`, low **`TPSA 34.47 A^2`** (CNS-penetrant space), `HBD 0`, `HBA 3` (ChEMBL HBA `4`), `RotB 5`, `0` Ro5 violations, `QED 0.6021`, **`PAINS 0`**, **`Brenk 0`**.

## 2. ChEMBL Bioactivities and Off-Target Pharmacology
- **Kappa-Opioid Receptor Binding (`CHEMBL1136656`, `PMID:12643930`)**: Displaces `[125I]-(D-Pro10)-Dynorphin A` from human **Kappa-type opioid receptor (`CHEMBL237`)** in HEK293 membranes with **`IC50 = 700.0 nM`** (`pChEMBL = 6.16`, `assay CHEMBL751852`), while selective over human Delta (`CHEMBL236`, `IC50 > 10,000.0 nM`) and Mu (`CHEMBL233`, `IC50 > 10,000.0 nM`) opioid receptors.
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.425 kcal/mol`) and zero hERG/cytotoxicity records, though `700 nM` CNS `KOR` engagement constrains peripheral NLRP3 dosing.

## 3. Audit Conclusion
- **Conclusion**: Preclinical status with zero human PK (`Cmax`/`%F`/`fu`), `700 nM` CNS Kappa-opioid off-target activity, and zero `NLRP3` data establishes `PK_LOW_EXPOSURE`.
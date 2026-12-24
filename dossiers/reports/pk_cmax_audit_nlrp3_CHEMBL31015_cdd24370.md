<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL31015 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL31015 -> NLRP3 (`nlrp3_CHEMBL31015`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Physicochemistry, and Reactive Structural Alerts
- **Clinical & Regulatory Status**: Strictly preclinical 5-(naphthalenylsulfonyl)-2,4-thiazolidinedione (`CHEMBL31015`, PubChem `CID 44280287`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL31015`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Properties & Reactive Alert**: `MW 413.48`, `ALogP 3.50`, `TPSA 89.54 A^2`, `HBD 1`, `HBA 6`, `RotB 5`, `0` Ro5 violations, `QED 0.6886`, `PAINS 0`, and **RDKit Brenk reactive alert `['thioester']`** (Dundee `thioester` alert on a C5-arylsulfonyl-thiazolidine-2,4-dione warhead carrying electrophilic/TZD ring-opening toxicity risk).

## 2. ChEMBL Bioactivities and Literature Context
- **In Vivo Mouse Screening (`CHEMBL1125159`, `PMID:2329563`)**: Evaluated for blood glucose reduction in diabetic *db/db* mice (`assay CHEMBL736037`) and scored **`Not Active`** (zero quantitative `nM` potency or PK parameters).
- **NLRP3**: Zero experimental `NLRP3` bioactivity (`docking -9.363 kcal/mol`).

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`), inactivity in mouse screening, and the RDKit Brenk `thioester` alert on a C5-sulfonyl-TZD warhead enforce `PK_SAFETY_BLOCK`.
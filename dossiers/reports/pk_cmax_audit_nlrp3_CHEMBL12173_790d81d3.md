<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL12173 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL12173 -> NLRP3 (`nlrp3_CHEMBL12173`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Physicochemistry, and Reactive Structural Alerts
- **Clinical & Regulatory Status**: Strictly preclinical C5-propargyl-arylsulfonyl-2,4-thiazolidinedione (`CHEMBL12173`, PubChem `CID 10717265`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL12173`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Properties & Reactive Alerts**: `MW 425.41`, `ALogP 3.00`, `TPSA 80.31 A^2`, `HBD 1`, `HBA 5`, `RotB 3`, `0` Ro5 violations, `QED 0.6042`, `PAINS 0`, and **two RDKit Brenk reactive/structural alerts: `thioester` and `triple_bond`** (Dundee `thioester` and `triple bond` alerts on a C5-sulfonyl-thiazolidine-2,4-dione warhead).

## 2. ChEMBL Bioactivities and Literature Context
- **In Vivo Mouse Efficacy (`CHEMBL1131377`, `PMID:9544208`)**: Oral dosing in *db/db* mice lowered blood glucose by only **`33.0%` at `100 mg/kg/day`** (`assay CHEMBL734610`), failing the `20 mg/kg/day` progression threshold (`PMID:9544208`), with zero `Cmax` or `fu` data.
- **NLRP3**: Zero experimental `NLRP3` bioactivity (`docking -9.37 kcal/mol`).

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`), weak `100 mg/kg/day` mouse activity, and dual RDKit Brenk reactive alerts (`thioester`, `triple_bond`) on a C5-sulfonyl-TZD warhead enforce `PK_SAFETY_BLOCK`.
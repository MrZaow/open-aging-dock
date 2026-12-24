<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL11940 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL11940 -> NLRP3 (`nlrp3_CHEMBL11940`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Physicochemistry, and Reactive Structural Alerts
- **Clinical & Regulatory Status**: Strictly preclinical C5-propargyl-phenylsulfonyl-2,4-thiazolidinedione (`CHEMBL11940`, PubChem `CID 10296935`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL11940`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Properties & Reactive Alerts**: `MW 439.44`, `ALogP 3.60`, `TPSA 80.31 A^2`, `HBD 1`, `HBA 5`, `RotB 3`, `0` Ro5 violations, `QED 0.7396`, `PAINS 0`, and **two RDKit Brenk reactive/structural alerts: `thioester` and `triple_bond`** (matching Dundee `thioester` and `triple bond` flags on an electrophilic C5-arylsulfonyl-thiazolidine-2,4-dione warhead with ring-opening/thiol-reactivity and CYP-inactivation liabilities).

## 2. ChEMBL Bioactivities and Literature Context
- **In Vivo Mouse Efficacy (`CHEMBL1131377`, `PMID:9544208`)**: Oral dosing in diabetic *db/db* mice lowered blood glucose by **`59.0%` at `100 mg/kg/day`** (`assay CHEMBL734610`) and **`<15.0%` at `20 mg/kg/day`** (`assay CHEMBL734611`), with zero quantitative `Cmax` or plasma `fu` reported.
- **NLRP3**: Zero experimental `NLRP3` bioactivity (`docking -9.538 kcal/mol`).

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`) combined with dual RDKit Brenk reactive alerts (`thioester`, `triple_bond`) on a C5-sulfonyl-TZD warhead enforces `PK_SAFETY_BLOCK`.
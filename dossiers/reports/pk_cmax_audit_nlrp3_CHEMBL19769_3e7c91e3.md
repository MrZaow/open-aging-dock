<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL19769 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL19769 -> NLRP3 (`nlrp3_CHEMBL19769`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical propargyl-benzimidazolone (`CHEMBL19769`, PubChem `CID 44272665`, `BDBM50140326`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL19769`/`BDBM50140326`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 391.49`, `ALogP 4.49`, `TPSA 52.15 A^2`, `HBD 2`, `HBA 3`, `RotB 3`, `0` Ro5 violations, `QED 0.647`, `PAINS 0`, `Brenk ['triple_bond']` (propargyl linker).

## 2. ChEMBL Bioactivities and In Vivo Oral Failure
- **NMDA Off-Target & Oral Inactivity (`CHEMBL1147596`, `PMID:14980668`)**: Potent **Glutamate NMDA receptor `Grin1/Grin2b` (`CHEMBL2096666`) antagonist (`[3H]ifenprodil` displacement `IC50 = 157.0 nM`, `pChEMBL = 6.80`, `assay CHEMBL750405`)**. Despite `157 nM` receptor affinity, `CHEMBL19769` was **`Not active`** upon oral (`p.o.`) administration in both the rat `6-OHDA` model (`assay CHEMBL789306`) and rat formalin pain test (`assay CHEMBL789308`), indicating inadequate oral/brain exposure.
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.396 kcal/mol`), zero cytotoxicity or hERG records.

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`), confirmed oral in vivo inactivity despite `157.0 nM` NMDA `Grin1/Grin2b` affinity, and zero `NLRP3` potency establish `PK_LOW_EXPOSURE`.
<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3310195 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL3310195 -> NLRP3 (`nlrp3_CHEMBL3310195`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical 2-substituted-5,6,7,8-tetrahydronaphthalene pteridinedione (`CHEMBL3310195`, PubChem `CID 118706339`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL3310195`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 293.33`, `ALogP 2.16`, `TPSA 78.61 A^2`, `HBD 2`, `HBA 3`, `RotB 1`, `0` Ro5 violations, `QED 0.7213`, `PAINS 0`, `Brenk 0`.

## 2. ChEMBL Bioactivities and Pan-Cellular Cytotoxicity
- **Broad Cytotoxicity & Intrinsic Apoptosis (`CHEMBL3351261`, `PMID:24657569`)**: 48 h MTT assays demonstrate general cytotoxicity across four human cell lines, including hepatocytes: **`HCT116` (`CHEMBL3879801`, `IC50 = 18.6 ug/mL`, `assay CHEMBL3375642`)**, **`MCF7` (`CHEMBL387`, `IC50 = 24.4 ug/mL`, `assay CHEMBL3375643`)**, **`HeLa` (`CHEMBL399`, `IC50 = 29.1 ug/mL`, `assay CHEMBL3375641`)**, and **`HepG2` (`CHEMBL395`, `IC50 = 39.9 ug/mL`, `assay CHEMBL3375640`)**. `PMID:24657569` links this scaffold to DNA damage/fragmentation and mitochondrial intrinsic apoptosis (`caspase-9`/`caspase-3`).
- **NLRP3**: Zero experimental `NLRP3` bioactivity (`docking -9.369 kcal/mol`).

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`) combined with pan-cellular cytotoxicity across 4 human lines (`18.6–39.9 ug/mL`) and apoptotic DNA-damage liabilities (`PMID:24657569`) enforces `PK_SAFETY_BLOCK`.
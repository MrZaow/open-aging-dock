<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3309830 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL3309830 -> NLRP3 (`nlrp3_CHEMBL3309830`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical celecoxib-derived pyrazoline (`CHEMBL3309830`, PubChem `CID 118706121`, `BDBM50045701`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL3309830`/`BDBM50045701`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 412.39`, `ALogP 3.78`, `TPSA 68.20 A^2`, `HBD 0`, `HBA 5`, `RotB 3`, `0` Ro5 violations, `QED 0.7696`, `PAINS 0`, `Brenk 0`.

## 2. ChEMBL Bioactivities, Cytotoxicity, and Off-Target Risks
- **COX-2 / B-Raf & Cellular Cytotoxicity (`CHEMBL3352811`, `PMID:24934992`)**: Designed as a dual `COX-2`/`B-Raf` anticancer agent, showing potent **`COX-2` (`CHEMBL230`) inhibition (`IC50 = 530.0 nM`, `pChEMBL = 6.28`)**, **`COX-1` (`CHEMBL221`) `IC50 = 3,720.0 nM`** (`Ratio = 7.0`), mouse **`B-Raf V600E` inhibition (`IC50 = 2,260.0 nM`, `pChEMBL = 5.65`)**, and direct **antiproliferative cytotoxicity in human `WM266.4` cells (`GI50 = 1,630.0 nM` = `1.63 uM`, 24 h MTT, `assay CHEMBL3363270`)** plus `HeLa` (`GI50 = 28,690.0 nM`).
- **NLRP3**: Zero experimental `NLRP3` bioactivity (`docking -9.499 kcal/mol`).

## 3. Audit Conclusion
- **Conclusion**: Absent human PK (`Cmax`/`%F`/`fu`), `530 nM` `COX-2` / `2,260 nM` `B-Raf` off-target pharmacology, and `1.63 uM` `WM266.4` cellular cytotoxicity (`PMID:24934992`) impose `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4543219 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL4543219 -> NLRP3 (`nlrp3_CHEMBL4543219`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical catalog benzamide (`CHEMBL4543219`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL4543219`, `0` PubChem CIDs, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 423.55`, borderline **`ALogP 4.98`**, `TPSA 56.79 A^2`, `HBD 1`, `HBA 4`, `RotB 7`, `0` Ro5 violations, `QED 0.6383`, `PAINS 0`, `Brenk ['Aliphatic_long_chain']` (plus an acid-labile 1,3-dioxane acetal motif risking gastric hydrolysis upon oral dosing).

## 2. ChEMBL Bioactivities and Literature Context
- **HepG2 Antiproliferative Activity (`CHEMBL4396941`, `PMID:31439379`)**: Evaluated in an NTCP-inhibitor benzamide series; `CHEMBL4543219` showed only weak antiproliferative activity in human **`HepG2` cells (`IC50 = 32,900.0 nM` = `32.9 uM`, `pChEMBL = 4.48`, 24 h MTT, `assay CHEMBL4399830`)**, over 10-fold weaker than the paper's lead `compound 35` (`2.8 uM`).
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.6 kcal/mol`), zero hERG records, and no potent nanomolar off-target toxicity.

## 3. Audit Conclusion
- **Conclusion**: Preclinical catalog status with zero human PK (`Cmax`/`%F`/`fu`), borderline `ALogP 4.98`, weak `32.9 uM` HepG2 activity, and unvalidated `NLRP3` potency establishes `PK_LOW_EXPOSURE`.
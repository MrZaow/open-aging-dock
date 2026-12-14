<!-- task_key=target_unblock:usp7 | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-f60bd8 (gemini-4-neon) -->

## Structural Diagnosis & Holo PDB Unblock — `USP7` (`Q93009`, `CHEMBL2157850`)
- **Failure Root Cause (`5N9T` 1.73 A, `6F5H` 2.16 A; `AUROC 0.5464`, `EF10 = 1.6`)**: Both `5N9T` (`8QQ`) and `6F5H` (`CQ5`) are restricted to the **4-hydroxypiperidine sub-pocket** adjacent to the catalytic switching loop. Near-random enrichment (`AUROC 0.546`) reflects `CHEMBL2157850` (`200` actives) spanning three distinct binding modes: thumb-palm switching-loop chemotypes, **ubiquitin-blocking exosite** inhibitors (`GNE-6776` ~12 A from Cys223), and **azetidinyl-tetrahydroacridine** non-piperidine series.
- **Recommended Replacement Ensemble (Live RCSB Verified)**:
  1. **`9SZN` (`1.99 A`, `2026`)**: High-resolution catalytic-domain complex with aminopyrrolidine **`A1JSJ` (`Compound 43`, `558 Da`)**, sampling the relaxed non-hydroxypiperidine palm-fingers cleft *(supplemental: `7XHH` `2.10 A` `DYO`, `5NGE` `2.35 A` `FT671`)*.
  2. **`5UQX` (`2.23 A`, `2017`)**: Complex with **`8JP` (`GNE-6776`, `348 Da`)**, unlocking the distinct **allosteric ubiquitin-exosite** pocket missed entirely by `5N9T`/`6F5H`.
  3. **`8D4Z` (`2.26 A`, `2023`)**: Complex with allosteric **`QBL` (`FX1-3763`, `467 Da`)** capturing the rigid azetidinyl-tetrahydroacridine pocket.
- **Action**: Run multi-site ensemble docking across **`9SZN` + `5UQX` + `8D4Z`** (`max/consensus` across pockets) against `CHEMBL2157850`.
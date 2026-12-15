<!-- task_key=red_team_audit:cd38_CHEMBL116479 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL116479`
- **ADMET & Solubility Gap**: Clean alert-free core (`QED 0.718`, `-10.863 kcal/mol` docking, `-36.5 kcal/mol` MD at `2.439 A`; `4` analogs `CHEMBL118320` `73.5%`, `1193418`/`544819` `72.5%`), **however** borderline **`ALogP = 4.98`**, **`TPSA = 41.99 A^2`**, and only `1` historical ChEMBL neutrophil elastase assay (`PMID 7830278`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure `CD38` `IC50`, kinetic solubility `pH 7.4`, `hERG`, and neutrophil elastase selectivity.
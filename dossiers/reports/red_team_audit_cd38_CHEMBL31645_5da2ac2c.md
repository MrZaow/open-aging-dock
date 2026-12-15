<!-- task_key=red_team_audit:cd38_CHEMBL31645 | type=red_team_audit | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL31645`
- **MedChem & Safety Audit**: Clean non-basic `7-azaindole-1-carbonyl-piperidine-benzoxazinone` (`MW 376.42`, `ALogP 3.32`, `TPSA 78.53 A^2`, `QED 0.744`, `0` PAINS/reactive alerts, `0` other ChEMBL `>=70%` analogs). Shares clean structural homology with confirmed `CD38` lead `CHEMBL59397` (`1.141 A` OpenMM MD RMSD, `-26.52 kcal/mol`, `-10.966 kcal/mol` docking).
- **Single Watchout & Verdict (`CONFIRMED`)**: Live ChEMBL records only `Oxytocin receptor Ki = 794.33 nM` (`CHEMBL1135944`). Advance to procurement & human `CD38` NADase `IC50` + `OXTR` selectivity check.
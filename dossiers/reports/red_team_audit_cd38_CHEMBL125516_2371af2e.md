<!-- task_key=red_team_audit:cd38_CHEMBL125516 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL125516`
- **Energetic & Permeability Check**: Clean `0`-alert quinazolinone-benzofuran acetic acid (`ALogP 3.04`, `TPSA 108.64 A^2`, `<10%` U-937 cytotoxicity at `100 uM`, `0` other ChEMBL `>=70%` cousins), **however** OpenMM MD shows weak `-14.74 kcal/mol` interaction energy (`2.821 A` RMSD).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run human `CD38` NADase `IC50` / `SPR` + `PAMPA` cell permeability.
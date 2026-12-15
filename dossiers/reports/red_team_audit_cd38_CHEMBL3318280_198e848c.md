<!-- task_key=red_team_audit:cd38_CHEMBL3318280 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL3318280`
- **Energetic & Epigenetic Watchouts**: Clean `0`-alert profile (`QED 0.793`, `ALogP 3.41`, `87.5%` HEK-293T viability at `5 uM`, `CHEMBL3352524`), **however** weak OpenMM MD binding energy (`-19.55 kcal/mol`, `2.287 A` RMSD) and `73.3%` neighbor `CHEMBL3109668` in a `PRMT1`/`PRMT5` methyltransferase scaffold class.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CD38` `IC50` alongside `PRMT1`/`PRMT5` counter-screen & microsome `t1/2`.
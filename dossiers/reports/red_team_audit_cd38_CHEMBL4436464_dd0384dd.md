<!-- task_key=red_team_audit:cd38_CHEMBL4436464 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL4436464`
- **Data Gap & Chirality**: Clean `0`-alert scaffold (`QED 0.720`, `ALogP 3.40`, `TPSA 74.61 A^2`, `-10.72 kcal/mol`, `0` close ChEMBL cousins, `1%` single screen), **however** wide MD RMSD (`2.876 A`), benzodioxan CYP metabolism, and racemic benzodioxan-ethylamide stereocenter need resolution.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test chiral-resolved `CD38` `IC50`, `hERG`, and hepatocyte `t1/2`.
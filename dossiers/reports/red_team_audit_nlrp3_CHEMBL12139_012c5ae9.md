<!-- task_key=red_team_audit:nlrp3_CHEMBL12139 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL12139`
- **K_ATP Vasorelaxation Alert**: Tight `1.016 A` MD RMSD (`ALogP 3.42`, `TPSA 106.5 A^2`, `3` analogs `CHEMBL275679`/`12339` `77.6%`, `11988` `71.6%`), **however** hits **`ABCC9 (SUR2A)` `pKD = 5.5` (`3.16 uM`)** and induces **`rat EC50 = 1,412.5 nM` (`Emax 90.8%`)** vasorelaxation—nearly `2x` stronger cardiovascular `SUR2A` activity than `CHEMBL11988` (`5.62 uM`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Rank behind `CHEMBL11988`/`CHEMBL109835`; run `NLRP3` ATPase `IC50` vs `SUR1`/`SUR2A`.
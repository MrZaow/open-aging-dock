<!-- task_key=red_team_audit:nlrp3_CHEMBL31015 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31015`
- **Warhead Stability Check**: Cleanly removes the internal alkyne seen in `CHEMBL11940`/`12173` (`QED 0.689`, `ALogP 3.50`, `TPSA 89.54 A^2`, `0` ChEMBL `>=70%` cousins), **however** retains the `C5-sulfonyl-TZD` (`Dundee:thioester` ring-opening/GSH electrophilicity alert) at `2.407 A` MD.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test `pH 7.4` GSH adduct stability and cell-free `NLRP3` ATPase `IC50`.
<!-- task_key=red_team_audit:nlrp3_CHEMBL264055 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL264055`
- **Activity Separation & Safety Gap**: Replacing `p-CF3` with `t-Bu` abolishes antiparasitic activity (`0%` `H. polygyrus` vs `100%` for `CHEMBL42648`/`2114941` `83.6%`), holding `1.424 A` MD (`QED 0.769`, `ALogP 4.41`). Still embeds an `N-acylurea` linker lacking any mammalian viability, `hERG`, or `NLRP3` potency measurements.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50`, HepG2 `CC50`, `hERG`, & plasma acylurea hydrolysis.
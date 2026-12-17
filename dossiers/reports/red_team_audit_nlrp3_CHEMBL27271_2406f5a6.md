<!-- task_key=red_team_audit:nlrp3_CHEMBL27271 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL27271`
- **Near-Threshold MD & Clean Properties**: Favorable `ALogP = 2.37`, measured `LogD = 2.41`, `PSA = 80.26 A^2`, `Ro5 = 0`, `0` structural alerts (`3` analogs `73.8–80.0%`), but `3.037 A` `MARGINAL_BINDER` falls just outside the `<3.0 A` threshold.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run multi-seed replicate OpenMM MD (`50 ns`) & cell-free `NLRP3` ATPase `IC50`.
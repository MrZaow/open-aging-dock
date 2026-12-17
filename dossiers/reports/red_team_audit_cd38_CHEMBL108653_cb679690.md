<!-- task_key=red_team_audit:cd38_CHEMBL108653 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL108653`
- **Clean Screens vs MD Drift**: `Ro5 = 0` (`ALogP 4.22`, `PSA 58.20 A^2`, `0` alerts), inert on `HIV-1 integrase (>100 uM)` and `Pol iota (89.1 uM)` (`2` analogs `71.8–72.5%`), **but** drifted past `3.0 A` (**`3.328 A` `MARGINAL_BINDER`**).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Verify replicate OpenMM `50 ns` MD stability before `CD38` testing.
<!-- task_key=red_team_audit:cd38_CHEMBL96483 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL96483`
- **Serotonin 5-HT2B & MD Check**: Clean `Ro5 = 0` (`ALogP 4.02`, `PSA 61.36 A^2`, `0` alerts), **but** failed `<3.0 A` MD (**`3.168 A` `MARGINAL_BINDER`**) and shows **`5-HT2B` `-Log KB < 7.5`** (`CHEMBL1202891`/`94661`/`96753` `71.9%`, requiring cardiac valvulopathy `5-HT2B` clearance).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `50 ns` MD, human `CD38 IC50`, & `5-HT2B` functional agonism/antagonism check.
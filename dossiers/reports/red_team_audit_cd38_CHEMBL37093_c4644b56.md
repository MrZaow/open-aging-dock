<!-- task_key=red_team_audit:cd38_CHEMBL37093 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL37093`
- **Ion-Channel & Dynamic Gap**: Clean `Ro5 = 0` (`ALogP 3.70`, `PSA 42.16 A^2`), **but** lacks OpenMM MD (`mv = None`) and inhibits **`5-HT3 IC50 = 1,479.11 nM`** (`CHEMBL37309` `75.0%`, `36854` `72.0%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD, `CD38` `e-NAD+` `IC50`, & `5-HT3`/`hERG` safety.
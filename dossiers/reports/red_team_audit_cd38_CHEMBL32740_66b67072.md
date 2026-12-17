<!-- task_key=red_team_audit:cd38_CHEMBL32740 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL32740`
- **GPCR Off-Target & Missing MD**: Strong consensus score (`-10.797 kcal/mol`, `Ro5 = 0`, `ALogP 4.24`, `PSA 65.64 A^2`), **but** lacks OpenMM MD (`mv = None`) and carries **`OXTR Ki = 125.89 nM`** (`CHEMBL31241` `74.2%`, `287067` `70.8%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD on `CD38` & test `IC50` vs `OXTR`.
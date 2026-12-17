<!-- task_key=red_team_audit:cd38_CHEMBL60323 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL60323`
- **V1a Counter-Screen & Missing MD**: Attractive drug-likeness (`QED = 0.8398`, `ALogP = 3.28`, `PSA = 49.85 A^2`, `Ro5 = 0`), **but** awaits MD (`mv = None`) and carries **`V1a receptor IC50 = 620.0 nM`** (`V2 > 100 uM`; `3` analogs `79.2–80.8%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD + `CD38` `IC50` vs `V1a` vasoconstriction margin.
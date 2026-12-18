<!-- task_key=red_team_audit:15pgdh_CHEMBL117767 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL117767`
- **Cysteine-Protease Reactivity Check**: `Ro5 = 0` (`ALogP 4.39`, `PSA 37.38 A^2`), `Cruzipain IC50 = 2,800 nM` / `Falcipain 2 = 9,200 nM` (`Rhodesain >> 10 uM`; `CHEMBL494847` `73.8%`, `513862` `70.5%`), & `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CatK/L/B`, `GSH` stability, `50 ns` MD, & `15-PGDH IC50`.
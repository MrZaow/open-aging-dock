<!-- task_key=red_team_audit:15pgdh_CHEMBL31984 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL31984`
- **Solubility & Potency Gap**: `1.637 A` MD (`-10.427 kcal/mol`, `CHEMBL31196` `84.2%`, `443515` `71.7%`, `28794` `71.4%`), **but** breaks `ALogP > 5` (`ALogP = 5.14`, `PSA = 38.33 A^2`, `Ro5 = 1`) and lacks direct biochemical `IC50` (`rat diet` `52–102%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure `15-PGDH IC50`, kinetic solubility, and `HepG2` cytotoxicity.
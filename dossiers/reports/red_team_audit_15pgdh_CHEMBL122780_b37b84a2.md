<!-- task_key=red_team_audit:15pgdh_CHEMBL122780 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL122780`
- **Pathway Selectivity Check**: `Ro5 = 0` (`QED = 0.7699`, `ALogP = 4.14`, `1.626 A` MD), **but** low `PSA = 29.46 A^2` and **`5-LOX IC50 = 3,500 nM`** (`52%` mouse activity; `CHEMBL123174` `81.6%`, `331310` `71.8%`, `122844` `70.7%`, `123537` `70.0%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish human `15-PGDH IC50 < 350 nM` (`>10x` margin over `5-LOX` / `COX`).
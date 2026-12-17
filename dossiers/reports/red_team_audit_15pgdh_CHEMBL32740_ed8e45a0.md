<!-- task_key=red_team_audit:15pgdh_CHEMBL32740 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL32740`
- **GPCR Liability & Missing MD**: `Ro5 = 0` (`ALogP 4.24`, `PSA 65.64 A^2`, `-10.291 kcal/mol`), **however** `md_verdict = None` and live ChEMBL reports **`OXTR Ki = 125.89 nM`** (`CHEMBL31241` `74.2%`, `287067` `70.8%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD plus human `15-PGDH IC50` (`>100x` over `OXTR` required).
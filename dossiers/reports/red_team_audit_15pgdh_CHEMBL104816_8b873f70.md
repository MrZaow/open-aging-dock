<!-- task_key=red_team_audit:15pgdh_CHEMBL104816 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL104816`
- **Clean GPCR Margin vs Potency Validation**: Clean `Ro5 = 0` (`ALogP 4.63`, `PSA 52.65 A^2`, `0` structural alerts, `1.520 A` MD), `CCR5` only `43%` (`IC50 > 10 uM`; `CHEMBL105109` `76.6%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify recombinant `15-PGDH IC50`, kinetic solubility (`ALogP 4.63`), & `hERG`.
<!-- task_key=red_team_audit:15pgdh_CHEMBL118413 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL118413`
- **Nuclear Receptor Selectivity Check**: Clean `Ro5 = 0` (`ALogP 3.66`, `PSA 75.63 A^2`, `1.912 A` MD) paired with **`PPAR-alpha EC50 = 1,300 nM`** (`CHEMBL122009` `87.8%`, `120574` `79.6%`, `120045` `72.5%`, `229888` `71.7%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Verify `15-PGDH IC50 < 130 nM` (`>10x` selectivity over `PPARalpha`/`PPARgamma`).
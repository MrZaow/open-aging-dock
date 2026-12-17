<!-- task_key=red_team_audit:15pgdh_CHEMBL37446 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL37446`
- **Sodium Channel Selectivity Check**: Clean `Ro5 = 0` (`QED 0.7593`, `ALogP 4.20`, `2.226 A` MD) paired with low `PSA = 32.34 A^2` and **`SCN2A (Nav1.2) IC50 = 4,600 nM`** (`CHEMBL282833` `90.2%`, `92918` `71.7%`, `92977`/`327859` `70.2%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Screen `Nav1.5`, `hERG`, and recombinant `15-PGDH IC50`.
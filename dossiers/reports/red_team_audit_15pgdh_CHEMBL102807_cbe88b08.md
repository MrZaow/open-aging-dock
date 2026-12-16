<!-- task_key=red_team_audit:15pgdh_CHEMBL102807 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL102807`
- **Cardiovascular PDE Counter-Screen**: Clean `ALogP = 3.10`, `PSA = 79.27 A^2`, `Ro5 = 0`, `0` alerts, `1.558 A` MD, **but** inhibits **`cGMP-specific PDE (PDE5) IC50 = 1,000 nM`** and **`PDE3B IC50 = 3,000 nM`** (`CHEMBL319217`/`103976` `100%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Verify recombinant `15-PGDH IC50 < 100 nM` (`>10x` over vasodilatory `PDE3B`/`PDE5`).
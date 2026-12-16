<!-- task_key=red_team_audit:15pgdh_CHEMBL111748 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL111748`
- **MT1/MT2 Selectivity Check**: Holds `1.098 A` MD (`-10.261 kcal/mol`, `QED = 0.7056`, `Ro5 = 0`, `0` alerts), with **`Melatonin receptor Kd = 962 nM` (`IC50 = 2,610 nM`)** and low `PSA = 38.33 A^2` (`CHEMBL324078` `87.8%`, `37721` `81.6%`, `3236044` `79.6%`, `290493` `79.2%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `15-PGDH IC50` (`<100 nM` needed) & peripheral polar modification (`PSA 38 -> >60 A^2`).
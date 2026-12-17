<!-- task_key=red_team_audit:15pgdh_CHEMBL114667 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL114667`
- **Sub-100 nM NMDA-2C Catch**: Despite `-11.013 kcal/mol` score (`2.421 A` MD), live ChEMBL records **`Glutamate receptor NMDA 2C IC50 = 98.0 nM`** (`CHEMBL114155` `85.2%`) in CNS-permeant space (`PSA 41.29 A^2`).
- **Verdict (`DOWNGRADE_RISK`)**: `98 nM` `GluN2C` CNS off-target liability.
<!-- task_key=red_team_audit:15pgdh_CHEMBL14792 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL14792`
- **Aspartic Protease Counter-Screen**: Clean `Ro5 = 0` (`ALogP 4.61`, `PSA 50.44 A^2`, `1.318 A` MD), **however** live ChEMBL records **`HIV-1 protease IC50 = 860.0 nM`** within a dense series (`CHEMBL15001` `86.7%`, `14751` `82.2%`, `15246` `78.7%`, `14262` `78.3%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish `15-PGDH IC50` (`<80 nM`) & human `BACE1`/`renin`/`cathepsin D` selectivity.
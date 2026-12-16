<!-- task_key=red_team_audit:15pgdh_CHEMBL109941 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL109941`
- **Class Pharmacology Check**: Standout `QED = 0.8558`, `-11.306 kcal/mol`, `1.511 A` MD (`ALogP 3.53`, `PSA 64.63 A^2`, `CID 13728788`, `4` analogs `78.2%` including `CHEMBL55977` glitazone cluster), **however** contains a classic **2,4-thiazolidinedione (`TZD`)** pharmacophore tested in L6/3T3-L1 glucose uptake.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Counter-screen human `PPAR-gamma` transactivation (avoid fluid retention) & `CYP`/`hepatocyte` tox vs `15-PGDH IC50`.
<!-- task_key=red_team_audit:nlrp3_CHEMBL9968 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL9968`
- **MD Instability & Data Void**: Fails `<3.0 A` OpenMM gate (**`3.553 A` `MARGINAL_BINDER`**, `-9.319 kcal/mol`) and carries zero ChEMBL activity records (`CHEMBL2062306` `100%`, `2062302`/`275453` `98.4%`, `ALogP 4.47`, `PSA 41.93 A^2`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Multi-seed `MD` check & cell-free `NLRP3` ATPase `IC50`.
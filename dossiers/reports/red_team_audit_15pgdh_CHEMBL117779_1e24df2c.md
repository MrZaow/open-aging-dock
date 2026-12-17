<!-- task_key=red_team_audit:15pgdh_CHEMBL117779 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL117779`
- **Clean Margin vs Validation Gap**: `Ro5 = 0` (`ALogP 4.23`, `PSA 63.25 A^2`, `0` alerts), weak `CDK5 IC50 = 16 uM` & `CDK2 > 100 uM` (`CHEMBL116615` `78.3%`), **but** `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD stability on `15-PGDH` & enzymatic `15-PGDH IC50`.
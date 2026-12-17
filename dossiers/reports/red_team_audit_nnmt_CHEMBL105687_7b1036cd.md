<!-- task_key=red_team_audit:nnmt_CHEMBL105687 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL105687`
- **Clean FTO-Open Chemical Matter**: `ALogP = 0.97`, `PSA = 86.46 A^2`, `Ro5 = 0`, `0` alerts, `0` close ChEMBL `>=70%` hits, `0` toxic activity records, **but** lacks OpenMM MD (`mv = None`) & `NNMT` biochemical `IC50`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Priority `nnmt` scaffold to queue for `50 ns` MD & enzymatic `NNMT` `IC50`.
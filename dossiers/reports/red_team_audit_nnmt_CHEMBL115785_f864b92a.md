<!-- task_key=red_team_audit:nnmt_CHEMBL115785 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL115785`
- **Clean Drug-Like Starter vs Validation Gap**: `QED = 0.8282`, `ALogP = 3.12`, `PSA = 57.53 A^2`, `Ro5 = 0`, `0` structural alerts (`CHEMBL1180168` `100%`, `1180169`/`151300` `77.1%`), **but** `md_verdict = None` & `0` bioactivity records.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD & recombinant `NNMT` `IC50`.
<!-- task_key=red_team_audit:nnmt_CHEMBL119807 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL119807`
- **Clean Properties vs Validation Gap**: Strong `QED = 0.818`, `ALogP = 3.34`, `PSA = 57.53 A^2`, `Ro5 = 0`, `0` alerts (`CHEMBL1180278` `100%`, `1180258`/`119008` `73.8%`), **but** `md_verdict = None` and lacks enzymatic `NNMT` potency.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD on `NNMT` & SAH-coupled `NNMT` `IC50`.
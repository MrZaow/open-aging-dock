<!-- task_key=red_team_audit:15pgdh_CHEMBL118595 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL118595`
- **Clean Off-Target Profile vs Missing MD**: `Ro5 = 0` (`ALogP 4.53`, `PSA 49.41 A^2`, `0` alerts), inert on `V1a (>100 uM)`, `V2 (40 uM)`, and `ROR-gamma (35.5 uM)` (`3` analogs `74.5–78.3%`), **but** `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD stability on `15-PGDH` & enzymatic `15-PGDH` `IC50`.
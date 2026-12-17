<!-- task_key=red_team_audit:15pgdh_CHEMBL4300972 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL4300972`
- **Clean Properties vs Validation Gap**: `QED = 0.7049`, `ALogP = 4.47`, `PSA = 52.57 A^2`, `Ro5 = 0`, `0` structural alerts (`CHEMBL4079960`/`4127295`/`4126482` `100%`), **but** `md_verdict = None` and `0` ChEMBL potency/safety assays.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD & recombinant `15-PGDH` `IC50` (+ `hERG` check).
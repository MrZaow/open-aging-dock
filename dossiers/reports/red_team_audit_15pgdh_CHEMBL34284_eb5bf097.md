<!-- task_key=red_team_audit:15pgdh_CHEMBL34284 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL34284`
- **Clean Safety Profile vs >4 A MD Drift**: Clean `Ro5 = 0` (`ALogP 3.62`, `PSA 75.63 A^2`, `0` alerts), weak `5-LOX < 50%` / `CysLT 10%` (`CHEMBL32975` `83.0%`, `284824` `79.6%`, `33702` `74.0%`), **but** **`4.011 A` `MARGINAL_BINDER`** exceeded the `4 A` unbinding boundary.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Re-test docking pose & `50 ns` replicate MD before `15-PGDH` assay.
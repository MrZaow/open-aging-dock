<!-- task_key=red_team_audit:nnmt_CHEMBL99971 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL99971`
- **Clean Safety Profile vs Dynamic Validation Gap**: Strong developability (`ALogP = 1.94`, `PSA = 94.83 A^2`, `Ro5 = 0`, `0` structural alerts, `PTP1B` inert at `12 mM`, `CHEMBL18550` `71.0%`), **but** lacks OpenMM MD (`mv = None`) and `NNMT` biochemical potency.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Priority `nnmt` candidate to queue for `50 ns` OpenMM MD & SAH-coupled `NNMT` `IC50`.
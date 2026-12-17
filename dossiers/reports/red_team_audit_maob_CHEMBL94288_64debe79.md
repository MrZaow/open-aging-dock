<!-- task_key=red_team_audit:maob_CHEMBL94288 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_CHEMBL94288`
- **Safety Clearance vs Validation Gap**: Clean `Ro5 = 0` (`ALogP 4.92`, `PSA 43.10 A^2`), `-6% to +6%` inert rodent readouts (`3` analogs `72.7–80.0%`), **but** `md_verdict = None` and lacks enzymatic `MAO` kinetics.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` MD, kinetic solubility, & human `MAO-B` vs `MAO-A` `IC50`.
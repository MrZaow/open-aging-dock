<!-- task_key=red_team_audit:15pgdh_CHEMBL3310925 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL3310925`
- **Peripheral Properties vs Data Gap**: Clean `Ro5 = 0` (`ALogP 3.77`, `PSA 101.02 A^2`, `0` structural alerts, `PDK1 30%`, `CHEMBL3310921` `74.6%`), **but** lacks OpenMM MD (`mv = None`) & quantitative potency.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD, kinome/`PDK1` counter-screen, & human `15-PGDH IC50`.
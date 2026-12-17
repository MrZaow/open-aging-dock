<!-- task_key=red_team_audit:15pgdh_CHEMBL115692 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL115692`
- **In Vivo Hemodynamic Signal**: Clean `Ro5 = 0` (`ALogP 3.16`, `PSA 71.70 A^2`), **but** lowers rat `SBP` by `12–23%` (`CHEMBL56023` `74.1%`, `2003171` `73.5%`, `301882` `70.4%`) and awaits OpenMM MD (`mv = None`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` MD, `ET-1/AT1/CaV1.2` GPCR-ion panel, & `15-PGDH IC50`.
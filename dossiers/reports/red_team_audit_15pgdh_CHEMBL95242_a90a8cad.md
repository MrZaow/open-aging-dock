<!-- task_key=red_team_audit:15pgdh_CHEMBL95242 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL95242`
- **PDE Margin & Missing MD**: Clean `Ro5 = 0` (`ALogP 3.34`, `PSA 42.68 A^2`), `44%` basal `PDE2` and `PDE3A` inhibition (`CHEMBL97546` `76.0%`), **but** `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD, quantitative `PDE3A`/`PDE2` `IC50`, & `15-PGDH IC50`.
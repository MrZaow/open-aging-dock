<!-- task_key=red_team_audit:15pgdh_CHEMBL96045 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL96045`
- **Clean Safety Profile vs Missing MD**: Attractive polarity (`ALogP = 2.60`, `PSA = 64.80 A^2`, `Ro5 = 0`, `0` alerts), inert on `PDE2` (`22%`) and `PDE3A` (`19%`) (`CHEMBL95298` `77.8%`, `1276683` `71.7%`, `198576` `71.2%`), **but** `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Priority polar hit for `50 ns` OpenMM MD & recombinant `15-PGDH` `IC50`.
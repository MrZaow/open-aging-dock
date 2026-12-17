<!-- task_key=red_team_audit:15pgdh_CHEMBL3317623 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL3317623`
- **Clean Safety & PK Profile vs Missing MD**: `QED = 0.8265`, `ALogP = 2.55`, peripheral `PSA = 101.66 A^2`, `Ro5 = 0`, `0` structural alerts, clean `ADMET CC50 > 31,000 nM` (`HCV EC50 = 3.21 uM`; `3` analogs `78.0–80.7%`), **but** awaits OpenMM MD (`mv = None`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Priority polar hit for `50 ns` OpenMM MD & recombinant `15-PGDH IC50`.
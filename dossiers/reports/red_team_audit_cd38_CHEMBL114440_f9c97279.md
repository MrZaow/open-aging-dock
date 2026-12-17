<!-- task_key=red_team_audit:cd38_CHEMBL114440 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL114440`
- **Clean Off-Target vs MD Stability**: `ALogP = 3.51`, `PSA = 86.88 A^2`, `Ro5 = 0`, `0` alerts, **`Lck IC50 > 40,000 nM`** (`CHEMBL324056` `74.0%`, `115562` `73.1%`, `114671` `72.5%`), **but** `3.283 A` `MARGINAL_BINDER` fails `<3.0 A` stability gate.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `MD` pose-check + human `CD38` `e-NAD+` `IC50`.
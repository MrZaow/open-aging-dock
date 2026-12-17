<!-- task_key=red_team_audit:nlrp3_CHEMBL23810 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL23810`
- **Clean Safety Profile vs MD Drift**: `Ro5 = 0` (`ALogP 2.83`, `PSA 54.51 A^2`, `0` alerts), low rodent signal (`10–11%`; `CHEMBL147703` `72.9%`, `23345` `72.2%`, `357243` `71.9%`), **but** **`3.235 A` (`MARGINAL_BINDER`)** exceeds `3.0 A` cutoff.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `50 ns` MD stability & cell-free `NLRP3` ATPase `IC50`.
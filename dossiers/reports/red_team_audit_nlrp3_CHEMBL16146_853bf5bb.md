<!-- task_key=red_team_audit:nlrp3_CHEMBL16146 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL16146`
- **Clean Off-Target vs MD Drift**: `Ro5 = 0` (`ALogP 4.50`, `PSA 58.56 A^2`, `0` alerts, `20%` mouse activity; `CHEMBL139968` `77.6%`, `343334` `77.4%`, `278688` `74.0%`), **but** **`3.156 A` (`MARGINAL_BINDER`)** exceeds `<3.0 A` cutoff.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `50 ns` MD stability & human `NLRP3` ATPase `IC50`.
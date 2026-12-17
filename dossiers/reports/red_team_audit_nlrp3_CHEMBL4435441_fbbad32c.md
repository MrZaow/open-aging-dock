<!-- task_key=red_team_audit:nlrp3_CHEMBL4435441 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL4435441`
- **Peripheral PK vs MD Drift**: Clean `ALogP = 2.25`, `PSA = 94.37 A^2`, `Ro5 = 0`, `0` alerts, weak `M. tuberculosis MIC90 25–50 uM` / `Unchecked 8.6 uM` (`3` analogs `72.6–82.1%`), **but** classified **`MARGINAL_BINDER` (`3.361 A` MD)**.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `MD` pose-check + human `NLRP3` ATPase `IC50`.
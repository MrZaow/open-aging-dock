<!-- task_key=red_team_audit:nlrp3_CHEMBL14369 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL14369`
- **Permeability & MD Drift Check**: Polar `ALogP = 1.91`, high `PSA = 123.51 A^2`, `Ro5 = 0`, `3` analogs (`72.1–81.5%`), **`3.197 A` (`MARGINAL_BINDER`)** MD drift.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run replicate `MD` pose validation, `PAMPA` permeability, & cell-free `NLRP3` ATPase `IC50`.
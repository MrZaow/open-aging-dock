<!-- task_key=red_team_audit:nlrp3_CHEMBL31986 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31986`
- **Sub-150 nM GPCR & MD Drift**: Exceeds `<3.0 A` OpenMM gate (**`3.070 A` `MARGINAL_BINDER`**) while carrying **`Oxytocin receptor (OXTR) Ki = 125.89 nM`** (`ALogP = 4.27`, `PSA = 75.63 A^2`, `0` close analogs).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-150 nM `OXTR` endocrine antagonism plus `>3.0 A` MD instability.
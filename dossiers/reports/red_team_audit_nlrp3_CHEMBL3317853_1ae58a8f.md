<!-- task_key=red_team_audit:nlrp3_CHEMBL3317853 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL3317853`
- **Combined MD Drift & High Lipophilicity**: Fails `<3.0 A` stability (**`MARGINAL_BINDER 3.369 A`**, `-9.736 kcal/mol`) AND breaks `Ro5 = 1` (**`ALogP = 5.52`**, `QED = 0.6081`) with `TASK-1` `20.2% @ 3 uM` across `4` bis-amide analogs (`76.3–84.6%`).
- **Verdict (`DOWNGRADE_RISK`)**: Unfavorable `ALogP 5.52` insolubility paired with `3.37 A` MD unbinding.
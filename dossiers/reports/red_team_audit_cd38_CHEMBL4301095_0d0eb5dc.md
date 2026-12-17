<!-- task_key=red_team_audit:cd38_CHEMBL4301095 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL4301095`
- **Triple Red Flag (MD + Ro5 + Series)**: Fails `<3.0 A` MD (**`MARGINAL_BINDER 3.312 A`**), breaks `Ro5 = 1` (**`ALogP = 5.11`**) at borderline `QED = 0.601`, and sits `98.3–100%` near `CHEMBL4127696`/`4301728`/`4129437` (`TRPV1`-class series flagged in `NLRP3` peer review).
- **Verdict (`DOWNGRADE_RISK`)**: Unstable `3.31 A` MD plus `ALogP > 5` liability.
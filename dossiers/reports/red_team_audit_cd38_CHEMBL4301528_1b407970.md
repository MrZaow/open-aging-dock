<!-- task_key=red_team_audit:cd38_CHEMBL4301528 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL4301528`
- **MD Instability & Extreme Lipophilicity**: Fails MD stabilization (**`4.326 A` `MARGINAL_BINDER`**), breaks `Ro5 = 1` (**`ALogP = 5.79`**), carries extreme apolar **`PSA = 15.27 A^2`**, and lacks ChEMBL safety profiling (`3` `100%` entries `4299885`/`4127153`/`4125688`).
- **Verdict (`DOWNGRADE_RISK`)**: Extreme insolubility risk and `4.33 A` pocket loss.
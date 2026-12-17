<!-- task_key=red_team_audit:15pgdh_CHEMBL58774 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL58774`
- **Triple Disqualifier (MD + Ro5 + NK1)**: Drifted to **`3.616 A` (`MARGINAL_BINDER`)**, breaks `Ro5 = 1` (**`ALogP = 5.39`**, **`PSA = 21.26 A^2`**), and blocks **`Substance-P (NK1) IC50 = 1,130 nM`** (`CHEMBL292237` `100%`).
- **Verdict (`DOWNGRADE_RISK`)**: Severe `ALogP > 5`, apolarity, `NK1` off-target, & `3.62 A` unbinding.
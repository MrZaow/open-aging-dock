<!-- task_key=red_team_audit:15pgdh_CHEMBL123458 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL123458`
- **Eicosanoid Off-Target & Lipophilicity**: Live ChEMBL documents **`5-LOX IC50 = 180.0 nM`** (`58%` mouse in vivo; `CHEMBL421278` `72.2%`, `331494` `70.3%`) alongside **`ALogP = 5.44` (`Ro5 = 1`)** and low `PSA = 20.23 A^2`.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-200 nM `5-LOX` pathway confounding and `ALogP > 5` liability.
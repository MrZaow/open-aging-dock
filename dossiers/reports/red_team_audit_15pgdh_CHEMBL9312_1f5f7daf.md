<!-- task_key=red_team_audit:15pgdh_CHEMBL9312 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL9312`
- **GPCR Off-Target & Lipophilicity**: Combines `Ro5 = 1` (**`ALogP = 5.25`**, `PSA = 41.13 A^2`) with sub-micromolar **`CCKAR Ki = 800.0 nM`** (`0` ChEMBL `>=70%` hits, `1.619 A` MD).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-uM `CCK-A` GPCR binding and `ALogP > 5` developability penalty.
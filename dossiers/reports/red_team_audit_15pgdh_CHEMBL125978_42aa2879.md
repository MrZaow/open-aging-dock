<!-- task_key=red_team_audit:15pgdh_CHEMBL125978 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL125978`
- **Leukotriene Off-Target & Lipophilicity**: Combines `ALogP = 5.30` (`Ro5 = 1`, `PSA 59.42 A^2`) and `3` `100%`-connectivity stereoisomer entries (`CHEMBL1205644`, `CHEMBL1205638`, `CHEMBL124709`) with **`Cysteinyl leukotriene receptor IC50 = 495.0 nM`**.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-500 nM `CysLT` antagonism plus excessive `ALogP > 5` lipophilicity.
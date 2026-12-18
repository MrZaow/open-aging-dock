<!-- task_key=red_team_audit:15pgdh_CHEMBL112738 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL112738`
- **Sub-500 nM ACAT & Ro5 Violation**: Breaks `Ro5 = 1` (**`ALogP = 5.33`**) while potently inhibiting **`ACAT IC50 = 470.0 nM`** (`CHEMBL113372` `82.6%`, `323811` `77.8%`, `113493` `70.2%`) without MD verification (`mv = None`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-500 nM lipid-esterase off-target & `ALogP > 5`.
<!-- task_key=red_team_audit:15pgdh_CHEMBL50557 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL50557`
- **Sub-250 nM Chemokine GPCR Off-Target**: Without MD verification (`mv = None`), live ChEMBL confirms **`C-C chemokine receptor type 3 (CCR3) IC50 = 200.0 nM`** (`CHEMBL43818` `81.5%`, `42948` `77.4%`, `43677` `76.6%`).
- **Verdict (`DOWNGRADE_RISK`)**: Potent `200 nM CCR3` immune chemokine antagonism off-target.
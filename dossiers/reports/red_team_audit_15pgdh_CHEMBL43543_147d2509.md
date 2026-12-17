<!-- task_key=red_team_audit:15pgdh_CHEMBL43543 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL43543`
- **Ro5 Violation & Human Tox**: Lacks MD (`mv = None`), fails `Ro5 = 1` (**`ALogP = 5.36`**, `QED 0.6127`), and exhibits `Homo sapiens IC50 = 15.6–36.4 uM` (`ADMET IC50 23.2 uM`; `CHEMBL42505` `91.7%`, `43420` `89.2%`, `47195` `88.9%`).
- **Verdict (`DOWNGRADE_RISK`)**: `ALogP > 5` lipophilicity and nonspecific cellular toxicity.
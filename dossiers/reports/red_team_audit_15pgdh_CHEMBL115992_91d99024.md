<!-- task_key=red_team_audit:15pgdh_CHEMBL115992 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL115992`
- **Physicochemical & Hepatic Off-Target**: `ALogP = 5.63` (`Ro5 = 1`, poor aqueous solubility) paired with **`Low-density lipoprotein receptor (LDLR) EC50 = 600.0 nM`** (`HepG2` `111%` induction; `CHEMBL113982` `74.1%`, `4932544` `70.4%`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-uM hepatic `LDLR` transcriptional activation plus excessive `ALogP 5.63` lipophilicity.
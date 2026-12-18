<!-- task_key=red_team_audit:15pgdh_CHEMBL112537 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL112537`
- **Ro5 Violation & Hepatic LDLR Class**: Without MD stabilization (`mv = None`), breaks `Ro5 = 1` (**`ALogP = 5.55`**) AND induces **`LDLR EC50 = 2,000 nM` (`50%` HepG2 activation)** (`3` analogs `80.8–82.4%`).
- **Verdict (`DOWNGRADE_RISK`)**: `ALogP 5.55` poor solubility plus hepatic `LDLR` activation.
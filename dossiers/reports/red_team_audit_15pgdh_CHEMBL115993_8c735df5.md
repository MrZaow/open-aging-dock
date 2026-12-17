<!-- task_key=red_team_audit:15pgdh_CHEMBL115993 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL115993`
- **Ro5 Violation & Hepatic LDLR Class**: Without MD stabilization (`mv = None`), breaks `Ro5 = 1` (`ALogP = 5.13`, borderline `QED = 0.6085`) and triggers **`LDLR EC50 = 3,800 nM` (`58%` HepG2 activation)** (`3` analogs `80.8–82.7%`).
- **Verdict (`DOWNGRADE_RISK`)**: Lipophilic insolubility (`ALogP 5.13`) and hepatic transcriptional off-target.
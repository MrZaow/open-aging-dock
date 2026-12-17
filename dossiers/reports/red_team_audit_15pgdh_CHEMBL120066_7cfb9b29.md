<!-- task_key=red_team_audit:15pgdh_CHEMBL120066 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL120066`
- **Combined MD Drift & Lipophilicity Penalty**: Despite `-11.159 kcal/mol` docking score, fails `<3.0 A` MD (**`3.158 A` `MARGINAL_BINDER`**), breaks `Ro5 = 1` (**`ALogP = 5.59`**), and has low `PSA = 29.10 A^2` (`MAPK14 = 11 uM`, `CHEMBL120127` `70.2%`).
- **Verdict (`DOWNGRADE_RISK`)**: Severe `ALogP 5.59` insolubility paired with `3.16 A` drift.
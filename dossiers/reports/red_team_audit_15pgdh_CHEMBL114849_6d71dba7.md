<!-- task_key=red_team_audit:15pgdh_CHEMBL114849 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL114849`
- **Picomolar Cytotoxic Antimitotic Catch**: Without MD validation (`mv = None`), live ChEMBL uncovers **`Tubulin IC50 = 720.0 nM`** (`58%` inhib) and extreme **`MDA-N cytotoxicity GI50 = 0.1 nM`** (`CHEMBL15778` `75.5%`), plus `ALogP = 5.11` (`Ro5 = 1`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-nanomolar mitotic spindle poison toxicity (`0.1 nM`).
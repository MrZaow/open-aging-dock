<!-- task_key=red_team_audit:maob_CHEMBL96233 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_CHEMBL96233`
- **Verified Immunosuppressant Catch**: Without MD validation (`mv = None`), live ChEMBL confirms **`rat MLR immunosuppressant IC50 = 220.0 nM`** and **`human HMLR IC50 = 3,100 nM`** (`CHEMBL330281` `82.4%`, `327268` `78.0%`, `432764` `77.8%`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-250 nM immune-suppressive off-target liability.
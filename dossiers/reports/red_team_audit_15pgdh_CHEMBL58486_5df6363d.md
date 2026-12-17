<!-- task_key=red_team_audit:15pgdh_CHEMBL58486 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL58486`
- **Endocrine Nuclear Receptor & Lipophilicity Catch**: Without MD validation (`mv = None`), breaks `Ro5 = 1` (**`ALogP = 5.52`**, `PSA = 36.36 A^2`) AND potently binds **`Estrogen receptor Ki = 210.0 nM`** (`ER-beta Ki = 660.0 nM`; `3` analogs `73.5–74.5%`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-250 nM estrogenic endocrine disruption and `ALogP > 5`.
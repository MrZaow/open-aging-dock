<!-- task_key=red_team_audit:cd38_CHEMBL41645 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL41645`
- **Matched-Pair Cytotoxicity Regression**: Compared to clean sibling `CHEMBL40936` (`MTD > 200`, `Vero MTL > 100 ug/mL`, `1.019 A` MD, `ALogP 3.19`), substituting the methylisoxazole with a flat `6-phenyl` ring raises `ALogP` to `3.90`, worsens **`Vero` minimum toxic level 8-fold (`12.5 ug/mL`, `CHEMBL1127020`)**, and sits in an antiviral analog series (`CHEMBL129102` `80.9%`, `41434` `79.6%`).
- **Verdict (`DOWNGRADE_RISK`)**: Strictly prefer clean matched-pair `CHEMBL40936`.
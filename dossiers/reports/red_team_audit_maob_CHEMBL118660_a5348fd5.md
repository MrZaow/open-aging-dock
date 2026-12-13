<!-- task_key=red_team_audit:maob_CHEMBL118660 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL118660` (`maob_CHEMBL118660`)
- **Selectivity Disadvantage**: Live ChEMBL confirms **`Vasopressin V2 receptor IC50 = 420 nM`** (`V1a IC50 = 1,600 nM`) across a `V2`-antagonist series (`CHEMBL118387` `93.6%`, `CHEMBL119087` `80.8%`), alongside `ALogP 5.19` and **`md_verdict = None`**. Matched-pair benzoxazine `CHEMBL116820` drops `V2` potency `10x` (`4,100 nM`) while keeping `-12.178 kcal/mol` and higher `QED` (`0.746` vs `0.669`).
- **Verdict (`DOWNGRADE_RISK`)**: Deprioritize behind cleaner matched-pair `CHEMBL116820`.
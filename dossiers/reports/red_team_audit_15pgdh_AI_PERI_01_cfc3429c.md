<!-- task_key=red_team_audit:15pgdh_AI_PERI_01 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_AI_PERI_01`
- **MD Ejection & Legacy NMDA Similarity**: Live OpenMM MD classifies this design as **`UNSTABLE_EJECTED` (`5.110 A` RMSD)**, while live ChEMBL `>=70%` search still maps `78.9%` similarity to **`CHEMBL115761` (`NMDA 1 IC50 = 420 nM`)**.
- **Verdict (`DOWNGRADE_RISK`)**: Pocket ejection (`5.110 A`) disqualifies progression.
<!-- task_key=red_team_audit:15pgdh_CHEMBL25730 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL25730` (`15pgdh_CHEMBL25730`)
- **PK & Metabolic Watchouts**: Naphthalene-free (`ET-1 IC50 = 9,800 nM`, `Kb 100 uM`, `1` neighbor `CHEMBL30078` `71.7%`), **however** displays looser MD drift (`2.821 A` RMSD) and pairs a `3,4-dimethylisoxazol-5-yl sulfonamide` (`CYP2C9` sulfamethoxazole-class alert) with an **`N-benzyl-aniline`** susceptible to rapid hepatic CYP N-debenzylation.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Rank behind `CHEMBL583284` and verify `15-PGDH` `IC50`, human microsome `CLint`, and `CYP2C9`.
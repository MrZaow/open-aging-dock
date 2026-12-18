<!-- task_key=red_team_audit:rock2_CHEMBL5314465 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL5314465` (`GEMLAPODECT`)
- **MD Ejection**: Unbound from the `ROCK2` active site in OpenMM MD (**`UNSTABLE_EJECTED`, `mean RMSD = 4.527 A`**, `1x50 ps`, `-10.216 kcal/mol`, weak `MM-int = -23.46 kcal/mol`), despite `Ro5 = 0` (`MW = 431.46`, `ALogP = 1.85`, `PSA = 106.65 A^2`, `QED = 0.5286`, `CID 57377410`, `0` alerts, `0` `hERG`/`ROCK2` assays).
- **Analogs >=70% & Potent CNS Confounder**: `2` close analogs (`CHEMBL3973796` `78.8%` **`PDE10A IC50 = 2.5 nM`**; `CHEMBL2180796` `71.4%` **`PDE10A IC50 = 0.1 nM`**) confirm potent CNS `PDE10A` pharmacology (`Tourette Syndrome`).
- **Verdict (`DOWNGRADE_RISK`)**: Confirmed `ROCK2` MD pocket ejection (`4.53 A`) paired with sub-nanomolar `PDE10A` CNS pharmacology.
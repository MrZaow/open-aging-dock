<!-- task_key=red_team_audit:rock2_CHEMBL301829 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL301829` (`CP-195543`)
- **MD & Ro5 Audit**: `STABLE_BINDER` (`1.893 A`, `-10.143 kcal/mol`, `MM-int = -34.98 kcal/mol`, `QED = 0.5876`), **`Ro5 = 1`** (**`ALogP = 5.36`**, `MW = 428.41`, `PSA = 66.76 A^2`, `CID 9823886`, `0` alerts, `0` `hERG`/`ROCK2` records).
- **Analogs >=70% & Primary Confounder**: `11` close analogs (`CHEMBL417364` `92.9%`, `52378` `84.7%`, `174924` `80.0%`). Live ChEMBL confirms potent **`Leukotriene B4 receptor` (`CHEMBL2095160`) `IC50 = 2.0-6.8 nM`** (`analogs IC50 = 5.0-38.0 nM`) immune chemotaxis blockade.
- **Verdict (`DOWNGRADE_RISK`)**: `Ro5 = 1` (`ALogP 5.36`) lipophilicity paired with `2 nM` `LTB4R` immunomodulatory confounding and unmeasured `hERG`/`ROCK2`.
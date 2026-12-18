<!-- task_key=red_team_audit:rock2_CHEMBL2107767 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL2107767` (`PALIRODEN`)
- **MD & Extreme Lipophilicity**: `STABLE_BINDER` (`1.647 A`, `-10.911 kcal/mol`, `MM-int = -46.46 kcal/mol`, `QED = 0.4546`), **`Ro5 = 1`** (**`ALogP = 6.70`**, `MW = 407.48`, **`PSA = 3.24 A^2`**, `HBA = 1`, `HBD = 0`, `0` ChEMBL alerts, `0` `hERG`/`ROCK2` assays).
- **Analogs >=70% & Series Liability**: Live similarity finds `2` tight analogs (`CHEMBL1512580` **`XALIPRODEN`** `78.4%`, `CHEMBL3183486` `78.4%`). Ultra-lipophilic biphenyl-tetrahydropyridine tertiary amines with `PSA = 3.24 A^2` carry severe non-specific binding, CNS exposure, and `hERG`/CYP liabilities.
- **Verdict (`DOWNGRADE_RISK`)**: Extreme `ALogP 6.70` (`Ro5=1`), `PSA 3.24 A^2` lipophilic amine flag, and xaliproden-class CNS pharmacology.
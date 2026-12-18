<!-- task_key=red_team_audit:rock2_CHEMBL349811 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL349811` (`TULOPAFANT`)
- **MD, Ro5 & Structural Alert**: `STABLE_BINDER` (`1.787 A`, `-10.509 kcal/mol`, `MM-int = -39.42 kcal/mol`, `QED = 0.4487`), **`Ro5 = 1`** (**`ALogP = 5.16`**, `MW = 425.51`, `PSA = 63.99 A^2`, `CAS 117101-67-4`, `CID 44370579`, `0` `hERG`/`ROCK2` assays). ChEMBL flags **`Ketone[MLSMR]`** on its benzophenone scaffold.
- **Analogs >=70% & Confounder**: `2` close analogs (`CHEMBL64449` `100%` `PAF-R Ki 31.8 nM`, `CHEMBL64716` `75.8%` `PAF-R Ki 273.8 nM`). Live ChEMBL confirms **`Platelet-activating factor receptor` (`CHEMBL250`) `IC50 = 11.0 nM`**.
- **Verdict (`DOWNGRADE_RISK`)**: `Ro5 = 1` (`ALogP 5.16`), low `QED 0.449`, benzophenone `Ketone` alert, and `11 nM` `PAF-R` antagonism.
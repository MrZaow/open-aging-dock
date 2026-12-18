<!-- task_key=red_team_audit:rock2_CHEMBL6068426 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL6068426` (`DELOCAMTEN`)
- **MD & Clean MedChem Metrics**: `STABLE_BINDER` (`1.530 A`, `-9.951 kcal/mol`, `MM-int = -30.16 kcal/mol`), `Ro5 = 0` (`MW = 377.39`, `ALogP = 2.38`, `PSA = 76.12 A^2`, `QED = 0.8427`, `CAS 2417411-02-8`, `CID 146586175`), `0` ChEMBL alerts, `0` `>=70%` analogs, `0` `hERG`/`ROCK2` records.
- **Primary Cardiovascular Confounder**: `MYK-224` / `BMS-986435` is an allosteric **cardiac myosin (`MYH6`/`MYH7`) ATPase inhibitor** (HCM/HFpEF class; mavacamten/aficamten family) carrying class risk of **excessive LVEF reduction / systolic heart failure** without echo-guided titration.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Requires recombinant `ROCK2` `IC50` vs cardiac myosin ATPase / cardiomyocyte contractility margin plus `hERG` (`CHEMBL240`).
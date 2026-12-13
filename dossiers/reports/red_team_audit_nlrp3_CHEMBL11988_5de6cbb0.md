<!-- task_key=red_team_audit:nlrp3_CHEMBL11988 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL11988` (`nlrp3_CHEMBL11988`)
- **MD & Analog Check**: Ultra-tight `NLRP3` `STABLE_BINDER` (`1.407 A` RMSD, `100%` persistence, `-9.845 kcal/mol`, `QED 0.733`), with `2` sulfonylurea neighbors `>=70%` (`CHEMBL268972` `76.6%`, `CHEMBL12139` `71.6%`).
- **Sulfonylurea Counter-Screen Requirement**: Live ChEMBL confirms **`ABCC9` (`SUR2A`) `pKD = 5.25` (`5.62 uM`)**, raising classic **`SUR1/ABCC8` K_ATP insulin-secretagogue hypoglycemia** risk typical of arylsulfonylureas (`NLRP3_W3_12` avoids sulfonylurea altogether).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run cell-free `NLRP3` ATPase `IC50` alongside **`SUR1 (ABCC8)` / `SUR2A (ABCC9)`** counter-screen (`>100x` selectivity window required).
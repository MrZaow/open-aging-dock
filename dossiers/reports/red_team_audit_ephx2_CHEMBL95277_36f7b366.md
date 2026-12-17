<!-- task_key=red_team_audit:ephx2_CHEMBL95277 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ephx2_CHEMBL95277`
- **Narrow In Vivo Therapeutic Index**: Despite `-12.110 kcal/mol` docking (`ALogP 3.26`, `PSA 108.47 A^2`, `CHEMBL416668` `71.4%`), live ChEMBL reports **`ADMET TD50 = 63.8 uM/kg` vs `ED50 = 26.2–28.4 umol/kg`** (`TI ~ 2.3x` acute toxicity margin) with zero MD (`mv = None`).
- **Verdict (`DOWNGRADE_RISK`)**: Unacceptably narrow systemic tolerability (`TI < 3x`) without MD stabilization.
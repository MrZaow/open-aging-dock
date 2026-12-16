<!-- task_key=red_team_audit:nlrp3_CHEMBL32740 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL32740`
- **Docking & Physicochemical Profile**: `-9.934 kcal/mol` consensus, `MD = 2.750 A` (`STABLE_BINDER`), `QED = 0.713`, `ALogP = 4.24`, `TPSA = 65.64 A^2`.
- **Live ChEMBL Off-Target Data**: Direct **`OXTR Ki = 125.89 nM`** antagonism/binding plus `2` structural analogs (`CHEMBL31241` `74.2%`, `CHEMBL287067` `70.8%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Requires `OXTR` selectivity (`>100x` ratio) and peripheral/macrophage `NLRP3` `IL-1beta` counter-screen alongside loose `2.75 A` MD review.
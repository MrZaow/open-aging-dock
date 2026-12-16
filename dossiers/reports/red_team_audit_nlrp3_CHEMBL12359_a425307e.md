<!-- task_key=red_team_audit:nlrp3_CHEMBL12359 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL12359`
- **Severe Vascular SUR2A Liability**: Live ChEMBL confirms **`rat vasorelaxant EC50 = 117.49 nM`** and **`ABCC9 (SUR2A) pKD = 6.61` (`245 nM`)** (`CHEMBL1135733`, `3` analogs `79.7–82.1%`), `>20x` more hypotensive than chromene lead `CHEMBL11988` (`SUR2A 5.62 uM`) with looser `2.255 A` MD.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-250 nM `SUR2A` / `117 nM` vasodilatory hypotension liability.
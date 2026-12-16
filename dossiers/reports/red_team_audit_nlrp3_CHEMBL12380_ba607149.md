<!-- task_key=red_team_audit:nlrp3_CHEMBL12380 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL12380`
- **Cardiovascular K_ATP Liability**: Despite `1.177 A` MD RMSD, live ChEMBL confirms **`rat vasorelaxant EC50 = 263.03 nM`** (`CHEMBL1135733`) and **`ABCC9 (SUR2A)` `pKD = 6.12` (`758 nM`)** (`3` close analogs `CHEMBL275679`/`12339` `80.7%`, `273637` `78.3%`)—**5–7x worse hypotension/vasodilation liability** than `CHEMBL11988`/`12139`.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar `SUR2A` hypotensive liability.
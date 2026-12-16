<!-- task_key=red_team_audit:15pgdh_CHEMBL28577 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL28577`
- **Spinal GlyT-2 Off-Target**: Clean `Ro5 = 0` (`ALogP 4.35`, `PSA 63.32 A^2`, `1.505 A` MD), **however** live ChEMBL reports **`GlyT-2 (SLC6A5) IC50 = 770.0 nM`** (`GlyT-1c > 10 uM`; `CHEMBL30144`/`1204824`/`1204851` `100%`, `CHEMBL29256` `78.7%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify recombinant `15-PGDH IC50` (`<75 nM` target) vs `GlyT-2` selectivity.
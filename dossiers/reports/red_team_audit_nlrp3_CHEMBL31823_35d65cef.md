<!-- task_key=red_team_audit:nlrp3_CHEMBL31823 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31823`
- **MD vs Off-Target Margin**: Achieves **`1.168 A` MD RMSD** (`ALogP 3.54`, `TPSA 83.88 A^2`, `QED 0.631`), **however** hits **`Oxytocin receptor` at `Ki = 398.11 nM`** inside a `40–63 nM` OXTR/vasopressin-related series (`CHEMBL285013` `80.6%`, `286979` `76.7%`, `287293` `73.5%`, sibling `CHEMBL32740` `126 nM`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Require cell-free `NLRP3` ATPase `IC50 < 100 nM` (`>4x` margin) alongside `OXTR`/`AVPR1A` & `hERG`.
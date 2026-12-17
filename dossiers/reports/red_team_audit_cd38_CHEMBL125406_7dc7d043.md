<!-- task_key=red_team_audit:cd38_CHEMBL125406 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL125406`
- **MD Drift & GPCR Check**: Despite strong docking (`-11.397 kcal/mol`, `Ro5 = 0`), OpenMM classified **`MARGINAL_BINDER` (`3.247 A` RMSD)**, while live ChEMBL flags **`OXTR IC50 = 3,000 nM`** (`PSA = 37.38 A^2`, `ALogP = 4.59`, `3` analogs `70.2–72.7%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Requires multi-seed `50 ns` replicate MD stabilization plus `CD38` `IC50` vs `OXTR` selectivity.
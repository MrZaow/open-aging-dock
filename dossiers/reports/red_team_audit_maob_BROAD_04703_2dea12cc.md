<!-- task_key=red_team_audit:maob_BROAD_04703 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_BROAD_04703` (`xaliproden`)
- **Top-Scoring MAO-B MD vs Off-Target Margin**: Achieves exceptional docking (`-13.027 kcal/mol`) and `STABLE_BINDER` MD (`1.535 A`, `-51.04 kcal/mol` MM-int) into the hydrophobic `MAO-B` substrate/FAD cavity (`max_tanimoto = 0.2769`). However, primary **`5-HT1A` agonism (`CHEMBL214`)**, `PSA = 3.24 A^2` amine lipophilicity, and missing `hERG` (`CHEMBL240`) / `MAO-B` vs `MAO-A` fluorometric data require counter-screening.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Human `MAO-B`/`MAO-A` `IC50` (kynuramine assay) + `5-HT1A`/`hERG` selectivity.
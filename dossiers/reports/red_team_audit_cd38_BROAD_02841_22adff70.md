<!-- task_key=red_team_audit:cd38_BROAD_02841 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ML298` (`cd38_BROAD_02841`)
- **MD & Cardiac/GPCR Alerts**: Achieves tight **`1.230 A` MD RMSD** (`-10.662 kcal/mol`, `QED 0.761`, `PLD2 IC50 = 355 nM` vs `PLD1 20 uM`, `3` analogs `85.0–86.4%`). **However**, prior `MLPCN` profiling flags **`>50%` binding at `hERG`, `MOR`, and `KOR` at `10 uM`** plus `CYP2D6 IC50 = 7.9 uM`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure `CD38` NADase `IC50` (`<100 nM` target for `>3.5x` margin over `PLD2`) alongside full `hERG` & `OPRM1/OPRK1` `IC50` curves.
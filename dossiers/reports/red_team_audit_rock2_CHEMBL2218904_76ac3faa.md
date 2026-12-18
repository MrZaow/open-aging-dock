<!-- task_key=red_team_audit:rock2_CHEMBL2218904 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL2218904` (`LORPIPRAZOLE`)
- **MD & Clean Drug-Likeness**: `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.871 A`, `100%` persistence, `-10.325 kcal/mol`, `MM-int = -39.92 kcal/mol`), **`Ro5 = 0`** (`MW = 405.47`, `ALogP = 3.56`, low `PSA = 37.19 A^2`, **`QED = 0.7797`**, `CID 13748845`, `bbw=0`), **`0` ChEMBL structural alerts**.
- **Missing Bioactivity & hERG**: `0` `>=70%` ChEMBL analogs, `0` direct bioactivities, `0` `hERG` (`CHEMBL240`), and `0` `ROCK2` (`CHEMBL2973`) records; arylpiperazine SARI anxiolytic scaffold with `PSA = 37.19 A^2` warrants monoamine and `hERG` profiling.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs recombinant `ROCK2` `IC50`, `hERG` patch-clamp, `5-HT`/`alpha1`/`D2` off-target panel, and `3x100 ps` MD replication.
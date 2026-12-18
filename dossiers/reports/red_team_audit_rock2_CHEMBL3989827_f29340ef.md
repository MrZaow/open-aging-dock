<!-- task_key=red_team_audit:rock2_CHEMBL3989827 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL3989827` (`BEFIPERIDE`)
- **MD & Clean MedChem Metrics**: `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.949 A`, `100%` persistence, `-10.175 kcal/mol`, `MM-int = -42.35 kcal/mol`), **`Ro5 = 0`** (`MW = 405.54`, `ALogP = 4.45`, low `PSA = 39.93 A^2`, `QED = 0.6074`, `CAS 100927-14-8`, `CID 182859`, `bbw=0`), **`0` ChEMBL structural alerts**.
- **Data Gaps**: `0` `>=70%` ChEMBL analogs, `0` direct ChEMBL activities, `0` `hERG` (`CHEMBL240`), and `0` `ROCK2` (`CHEMBL2973`) records on this CNS benzofuran-piperazine scaffold.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs recombinant `ROCK2` `IC50`, `hERG` patch-clamp (`ALogP 4.45` basic amine), monoamine GPCR panel, and `3x100 ps` MD replication.
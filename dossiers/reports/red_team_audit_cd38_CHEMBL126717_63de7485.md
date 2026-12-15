<!-- task_key=red_team_audit:cd38_CHEMBL126717 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL126717`
- **Selectivity Comparison**: Shares camphorsulfonyl core with clean `PROMISING_NOVEL` lead `cd38_CHEMBL125343` (`AVP 100 uM`, `OTR 10 uM`), **however** saturation raises `OTR IC50` to `1,100 nM` (`V1R 7,900 nM`, `CHEMBL1125325`; `1` analog `CHEMBL129268` `88.9%`) with `2.404 A` mean MD RMSD.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test behind `CHEMBL125343` in `CD38` `IC50` alongside `OXTR`/`AVPR1A` & `hERG`.
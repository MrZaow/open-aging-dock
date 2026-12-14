<!-- task_key=red_team_audit:cd38_BROAD_01278 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CW-008` (`cd38_BROAD_01278`)
- **MD Update & Risk**: Unlike earlier pending status, `CW-008` now passes OpenMM MD (**`STABLE_BINDER 1.630 A`** RMSD at `-10.846 kcal/mol`, `1` ChEMBL neighbor `CHEMBL4303707` `75.4%`). Still limited by modest `QED = 0.461` (`ALogP 3.81`), uncharacterized `PKA/CREB` transcriptional target (`PMID 22886506`), and zero `CD38`/`hERG` measurements.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CD38` NADase `IC50` alongside `hERG` and `CREB` reporter selectivity.
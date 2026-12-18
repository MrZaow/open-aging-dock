<!-- task_key=red_team_audit:ephx2_BROAD_02802 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ephx2_BROAD_02802` (`MK-0557`)
- **Metrics vs Primary Confounder**: Very tight MD stability (`STABLE_BINDER`, `1.045 A`, `100%` persistence, `-41.69 kcal/mol` MM-int, `QED 0.6719`, `PSA 86.11 A^2`, `bbw=0`). However, ChEMBL (`CHEMBL595573`, `CAS 328232-95-7`) shows **`Neuropeptide Y receptor type 5` (`NPY5R`) `IC50 = 1.259-2.1 nM`, `Ki = 1.6 nM`**, with missing ChEMBL `hERG` (`CHEMBL240`) and `EPHX2` enzymatic potency.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Requires recombinant human `sEH/EPHX2` `IC50` determination against `1.6 nM` `NPY5R` antagonism and `hERG` patch-clamp.
<!-- task_key=red_team_audit:rock2_BROAD_00695 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_BROAD_00695` (`bictegravir`)
- **Chelator Artifact Check & Patent Risk**: Approved oral antiviral (`CHEMBL3989866`, `CAS 1611493-60-7`, `yr=2018`, `bbw=0`, `QED 0.7422`, `PSA 100.87 A^2`) inhibits HIV-1 integrase (`IC50 = 7.5 nM`, `EC50 = 1.0-3.1 nM`) via a metal-chelating carbamoylpyridone scaffold. Lacks OpenMM MD (`md_verdict=None`), `ROCK2` kinase assay data, `hERG`, and CoM patent FTO.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Direct `ROCK2` enzymatic `IC50` (and `ROCK1` selectivity) + `hERG` + `50 ns` MD validation.
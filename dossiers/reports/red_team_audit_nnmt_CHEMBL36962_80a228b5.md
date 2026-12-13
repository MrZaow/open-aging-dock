<!-- task_key=red_team_audit:nnmt_CHEMBL36962 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL36962` (`nnmt_CHEMBL36962`)
- **Fragment Assessment**: Clean Ro3-compliant tetrahydroquinoline-acetic acid (`QED 0.812`, `0` known mammalian off-targets, `1` neighbor `CHEMBL37601` `70%`), **however** **`md_verdict = None`** and docking is only `-8.695 kcal/mol` (`MW 225.7`), leaving high likelihood of `>10 uM` potency until elaborated toward the `SAH` pocket.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue OpenMM MD (`+SAH`) and run `NNMT` SPR/MTase-Glo fragment screen (`<=500 uM`) to validate binding mode.
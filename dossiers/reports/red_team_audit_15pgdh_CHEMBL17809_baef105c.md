<!-- task_key=red_team_audit:15pgdh_CHEMBL17809 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL17809` (`15pgdh_CHEMBL17809`)
- **Matched-Pair Cleanliness**: Superior to thioether sibling `CHEMBL17533`: replaces `-SCH2-` with stable `-OCH2-` ether, eliminates `CysLT1` off-target (`-3.0%` vs `85%`), improves `QED` (`0.722`) and MD RMSD (`2.593 A` vs `2.990 A`), with `2` analogs (`CHEMBL277748` `74.0%`, `CHEMBL17774` `73.1%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Arylsulfonylimide (`-NHSO2CF3`) acidity can drive high plasma protein binding and aldehyde-oxidase `2-quinoline` clearance; run `15-PGDH` `IC50` `+/- 10%` HSA and hepatocyte `S9` stability.
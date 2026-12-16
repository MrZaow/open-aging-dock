<!-- task_key=red_team_audit:nlrp3_CHEMBL59756 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL59756`
- **Alert & Selectivity Check**: Clean polarity (`ALogP 3.36`, `QED 0.692`, `0` close ChEMBL cousins) and looser `2.484 A` MD (`2.4x` wider than on `cd38`), **however** carries `Dundee:beta-keto/anhydride` and `MLSMR:Dye 11` alerts plus `COX IC50 = 5,000 nM` / `5-LOX = 17,000 nM`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50` vs `COX-1/2` & `pH 7.4` hydrolysis.
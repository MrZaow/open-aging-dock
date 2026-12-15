<!-- task_key=red_team_audit:cd38_CHEMBL60165 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL60165`
- **MD Update & Alert Check**: Newly passes OpenMM MD (`STABLE_BINDER 1.385 A`, `-10.639 kcal/mol`, `0` close ChEMBL cousins) with attractive `QED = 0.815` / `ALogP 2.26`, **however** carries `Dundee:beta-keto/anhydride` and `MLSMR:Dye 11` alerts on the pyrazolyl-amide (`1.733 kcal/mol` docking spread) and inhibits `COX` (`6,200 nM`) / `5-LOX` (`20,000 nM`) (`CHEMBL1125134`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CD38` `IC50` vs `COX-1/2`, `5-LOX`, & buffer stability.
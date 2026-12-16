<!-- task_key=red_team_audit:15pgdh_CHEMBL106417 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL106417`
- **Basic Tertiary Amine & Potency Check**: Clean `Ro5 = 0` (`ALogP 4.22`, measured `LogP 3.84`, `PSA 36.36 A^2`, `0` alerts, `1.598 A` MD, `CID 15737995`, `CHEMBL321436` `78.6%`), mild `24%` PMA ear-edema suppression (`100 ug`), **but** basic tertiary pyrrolidine-diarylethanol raises standard `hERG` risk.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish `15-PGDH IC50` & `hERG` patch-clamp clearance.
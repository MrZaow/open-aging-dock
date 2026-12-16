<!-- task_key=red_team_audit:15pgdh_CHEMBL120277 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL120277`
- **Ion-Channel & Potency Check**: Clean `QED = 0.7496`, `ALogP = 3.70`, `Ro5 = 0`, `0` alerts (`1.235 A` MD, `CID 11254426`, `CHEMBL5572813` `71.8%`), only weak `S. aureus MIC 64 ug/mL` / `E. coli 64-128 ug/mL`, **but** basic piperidine + `naphthalene` (`PSA 40.71 A^2`) carries typical `hERG` affinity risk.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish human `15-PGDH IC50` (`SW033291` comparator) & `hERG` patch-clamp clearance.
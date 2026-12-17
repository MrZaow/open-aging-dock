<!-- task_key=red_team_audit:15pgdh_CHEMBL4436149 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL4436149`
- **Peripheral PK vs Heterocycle Stability**: Clean `ALogP = 2.49`, peripheral `PSA = 100.35 A^2`, `Ro5 = 0`, `1.962 A` MD (`CID 155511673`, `3` analogs `73.7–85.5%`), `B. subtilis MIC 8 ug/mL`, **but** contains a potentially hydrolysable `1,3,4-oxadiazol-2(3H)-one` carbonyl.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test `pH 7.4` buffer/plasma stability, `HepG2 CC50`, & `15-PGDH IC50`.
<!-- task_key=red_team_audit:15pgdh_CHEMBL115779 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL115779`
- **Hepatic LDLR Counter-Screen**: Clean `Ro5 = 0` (`ALogP 4.65`, `PSA 78.43 A^2`, `1.964 A` MD, `CID 10786035`, `CHEMBL115183` `71.7%`), **but** activates **`LDL receptor` up-regulation (`EC50 = 2,000 nM`, `HepG2 75%`)** (unlike matched `CHEMBL115768` at `3%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish `15-PGDH IC50 < 200 nM` (`>10x` margin over `LDLR`).
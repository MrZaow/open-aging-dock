<!-- task_key=red_team_audit:15pgdh_CHEMBL3310767 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL3310767` (`15pgdh_CHEMBL3310767`)
- **GPCR Off-Target**: `2.524 A` `STABLE_BINDER` (`ALogP 3.48`, `QED 0.750`), **still shows `Metabotropic glutamate receptor 5 (GRM5) EC50 = 2,570 nM`** (`68%` activity across `4` analogs `CHEMBL3310759` `88.0%`, `3310766`/`764`/`763` `~80%`). Also introduces a basic secondary benzylic pyridine amine (`CYP2D6` / brain-penetrant `mGlu5` modulation risk).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Require `15-PGDH` `IC50 < 100 nM` (`>25x` over `mGlu5`), `CYP2D6` inhibition check, and `hERG` counter-screen.
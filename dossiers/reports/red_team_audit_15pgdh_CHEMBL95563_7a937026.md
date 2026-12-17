<!-- task_key=red_team_audit:15pgdh_CHEMBL95563 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL95563`
- **Drug-Likeness & Novelty vs Ion-Channel Check**: **`QED = 0.901`**, `ALogP = 3.73`, `PSA = 41.57 A^2`, `Ro5 = 0`, `0` alerts, **`0` ChEMBL `>=70%` hits**, **`KCNQ2` (`Kv7.2`) assay `101%` control** (`requires potency verification` + `md_verdict = None`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD, `KCNQ2`/`hERG` electrophysiology, & `15-PGDH` `IC50`.
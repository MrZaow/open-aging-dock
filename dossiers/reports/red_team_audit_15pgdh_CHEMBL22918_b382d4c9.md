<!-- task_key=red_team_audit:15pgdh_CHEMBL22918 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL22918`
- **Favorable PK Profile vs CCKAR Off-Target**: Excellent physicochemical properties (`ALogP 2.69`, `PSA 86.71 A^2`, `Ro5 = 0`, `0` alerts, `0.921 A` MD), paired with **`Cholecystokinin type A (CCKAR) IC50 = 290.0 nM`** (`CCKBR > 10,000 nM`; `CHEMBL277661` `100%`, `CHEMBL433222` `75.0%`, `CHEMBL279922` `74.1%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Counter-screen `CCKAR` gallbladder/GI motility off-target vs recombinant `15-PGDH` `IC50`.
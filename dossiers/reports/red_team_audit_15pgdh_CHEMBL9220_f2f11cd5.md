<!-- task_key=red_team_audit:15pgdh_CHEMBL9220 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL9220`
- **Nanomolar CCK1R Off-Target**: Despite `QED = 0.7509` and `1.182 A` MD, live ChEMBL confirms **`Cholecystokinin receptor type A (CCKAR) Ki = 180.0 nM`** with low polar surface (`PSA = 44.89 A^2`, `ALogP = 3.61`).
- **Verdict (`DOWNGRADE_RISK`)**: Potent `180 nM` `CCKAR` biliary/gastric signaling off-target.
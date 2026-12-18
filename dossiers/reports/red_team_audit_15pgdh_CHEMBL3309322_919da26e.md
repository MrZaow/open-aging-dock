<!-- task_key=red_team_audit:15pgdh_CHEMBL3309322 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL3309322`
- **MD Instability vs Clean Screens**: `QED = 0.7797`, `ALogP = 3.80`, `PSA = 51.22 A^2`, `Ro5 = 0`, `0` ChEMBL `>=70%` hits, inert `BoNT/A IC50 = 570 uM`, **but** **`4.016 A` `MARGINAL_BINDER`** requires pose/stability rescue.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Re-dock and run replicate `50 ns` MD prior to enzymatic `15-PGDH IC50`.
<!-- task_key=red_team_audit:15pgdh_CHEMBL49020 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL49020`
- **CB1 Selectivity Margin**: Clean `ALogP = 2.87`, `PSA = 65.20 A^2`, `Ro5 = 0`, `1.948 A` MD (`CID 10991220`, `CLIP 2.31`), **but** rises to `64.0%` **`CB1` radioligand displacement at `10 uM`** (`vs 44.3%` for `CONFIRMED` phenylpropyl `CHEMBL52390`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify `CB1` `IC50` vs `15-PGDH IC50` (`prefer CHEMBL52390`).
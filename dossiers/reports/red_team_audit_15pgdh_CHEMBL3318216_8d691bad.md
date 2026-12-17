<!-- task_key=red_team_audit:15pgdh_CHEMBL3318216 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL3318216`
- **Clean PK vs Fluorescence/Antioxidant Check**: `ALogP = 2.47`, `PSA = 79.54 A^2`, `Ro5 = 0`, `1.973 A` MD (`CID 24285644`, `4` analogs `80.4–86.7%`), antioxidant `76.4% @ 150 uM`, **but** `2-oxo-2H-chromene-3-carboxamide` (coumarin) interferes with `340/460 nm` NADH/NAD+ fluorescence assays.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure `15-PGDH IC50` via orthogonal **`LC-MS` PGE2 depletion** + human S9 `O-glucuronidation` check.
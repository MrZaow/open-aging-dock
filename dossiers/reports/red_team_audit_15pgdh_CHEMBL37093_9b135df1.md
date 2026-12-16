<!-- task_key=red_team_audit:15pgdh_CHEMBL37093 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL37093`
- **5-HT3 Ion Channel Counter-Screen**: Clean `Ro5 = 0` (`ALogP 3.70`, `PSA 42.16 A^2`, `1.457 A` MD), paired with **`5-HT3 receptor IC50 = 1,479.11 nM`** (`CHEMBL37309` `75.0%`, `CHEMBL36854` `72.0%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish `15-PGDH IC50 < 150 nM` (`>10x` margin over `5-HT3` / `hERG`).
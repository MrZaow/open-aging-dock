<!-- task_key=red_team_audit:15pgdh_CHEMBL27073 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL27073`
- **GPCR Counter-Screen**: Clean `Ro5 = 0` (`QED = 0.785`, `ALogP 3.31`, `PSA 75.44 A^2`, `2.591 A` MD) paired with **`Endothelin-1 receptor IC50 = 840.0 nM`** (`CHEMBL287451` `83.7%`, `281511` `72.5%`, `27065` `70.8%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `15-PGDH IC50 < 84 nM` (`>10x` margin over `ETAR/ETBR`).
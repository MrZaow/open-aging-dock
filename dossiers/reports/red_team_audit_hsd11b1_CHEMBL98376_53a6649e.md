<!-- task_key=red_team_audit:hsd11b1_CHEMBL98376 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `hsd11b1_CHEMBL98376`
- **Steroid-Carrier Confounding Risk**: `Ro5 = 0`, `0` close ChEMBL analogs, **however** recorded against **`Corticosteroid-binding globulin (CBG)`** (`Log 1/K = -5.0`) and **`SHBG`** (`-8.176`), risking free-cortisol hormone displacement, with no `MD` (`mv = None`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` MD plus `11beta-HSD1`/`HSD2`/`CBG`/`SHBG` selectivity.
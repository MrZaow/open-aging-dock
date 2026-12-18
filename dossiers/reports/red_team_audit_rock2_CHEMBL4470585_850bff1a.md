<!-- task_key=red_team_audit:rock2_CHEMBL4470585 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL4470585` (`GSK2798745`)
- **MD & Physicochemical Fit**: `STABLE_BINDER` (`2.397 A`, `-10.456 kcal/mol`, `MM-int = -26.34 kcal/mol`, `QED = 0.6273`), `Ro5 = 0` (`MW = 460.54`, `ALogP = 3.90`, `PSA = 117.16 A^2`, `CID 71227359`, `0` alerts, `F = 59%`, `CL = 6.5 mL/min/kg`).
- **Analogs >=70%, hERG Flag & Primary Confounder**: `7` analogs (`CHEMBL4588831` `88.9%`, `4447940` `82.2%`, `4447221` `77.9%`, `4870326` `76.2%`). **`CHEMBL4870326` (`76.2%`) carries a live `hERG` (`CHEMBL240`) inhibition flag at `<=10 uM`**, while parent inhibits **`TRPV4` (`CHEMBL3119`/`2775`) at `IC50 = 1.6-2.0 nM`** (`analogs 1.2-60 nM`), hits `MUTYH` (`47.1%`), and has `0` `ROCK2` data.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `ROCK2` `IC50` vs `1.6 nM` `TRPV4` margin and direct parent `hERG` patch-clamp.
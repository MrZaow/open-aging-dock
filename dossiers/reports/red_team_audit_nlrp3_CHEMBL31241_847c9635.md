<!-- task_key=red_team_audit:nlrp3_CHEMBL31241 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31241`
- **Series Comparison**: Replacing `7-azaindole` (`CHEMBL31645`) with `indole` increases `ALogP` (`3.93` vs `3.32`), loosens MD (`1.570 A` vs `1.392 A`), and tightens off-target **`Oxytocin receptor Ki = 199.53 nM`** (`4x` stronger than `CHEMBL31645`; `3` analogs `70.3–87.5%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Prioritize `CHEMBL31645`; require `NLRP3` ATPase `IC50 < 50 nM` (`>4x` over `OXTR`) + `AVPR1A`.
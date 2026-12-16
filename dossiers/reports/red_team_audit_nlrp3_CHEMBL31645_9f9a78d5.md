<!-- task_key=red_team_audit:nlrp3_CHEMBL31645 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31645`
- **Dual-Target Interest & GPCR Check**: Identical clean `0`-alert `0`-cousin scaffold (`QED 0.744`, `ALogP 3.32`, `TPSA 78.53 A^2`) confirmed on `CD38` (`1.141 A` MD) and holding **`1.392 A` MD RMSD** on `NLRP3` (`-9.994 kcal/mol`). Only known bioactivity is **`Oxytocin receptor Ki = 794.33 nM`** (`AVPR1A`/`V2` untested).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50` (`<200 nM` target) + `OXTR`/`AVPR1A`/`hERG` counter-screens.
<!-- task_key=red_team_audit:15pgdh_CHEMBL123130 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL123130`
- **Thermoregulatory Ion-Channel Check**: `QED = 0.8128`, `ALogP = 3.93`, `PSA = 61.44 A^2`, `Ro5 = 0` (`CHEMBL123812` `76.0%`, `120735` `73.1%`), **`TRPV1 pKb < 6.6`** (`IC50 > 251 nM`), & `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD, quantitative `TRPV1` functional `IC50`, & `15-PGDH IC50`.
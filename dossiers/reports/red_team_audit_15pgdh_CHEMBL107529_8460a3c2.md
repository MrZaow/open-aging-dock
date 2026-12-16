<!-- task_key=red_team_audit:15pgdh_CHEMBL107529 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL107529`
- **CNS Dopamine & PSA Check**: `Ro5 = 0`, `0` close ChEMBL analogs, `1.649 A` MD (`-9.846 kcal/mol`), low `PSA = 34.20 A^2`, and weak/modest **`D2 Ki = 3,200–3,400 nM`**, `D3 Ki = 6,800 nM`, `D1A Ki = 39,000 nM`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Establish `15-PGDH IC50 < 300 nM` (`>10x` over `D2`) and `hERG` patch-clamp clearance.
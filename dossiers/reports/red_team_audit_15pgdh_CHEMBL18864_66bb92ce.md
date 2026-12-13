<!-- task_key=red_team_audit:15pgdh_CHEMBL18864 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL18864` (`15pgdh_CHEMBL18864`)
- **Selectivity Disadvantage**: Ultra-tight `1.230 A` MD RMSD (`100%` persistence), **however** live ChEMBL records **`CysLT1 Ki = 115.0 nM`** (`IC50 = 200 nM`, `4` close leukotriene analogs `CHEMBL18833` `89.6%`, `18564` `85.7%`, `279770` `84.0%`, `18381` `82.4%`)—**2.4x stronger off-target `CysLT1` blockade** than `CHEMBL19136` (`275 nM`) alongside `2-quinoline` aldehyde-oxidase metabolism.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test `15-PGDH` `IC50` (`<20 nM` target) vs `CysLT1` and human `S9` AO clearance, prioritizing `CysLT1`-clean `CHEMBL17809`/`CHEMBL4543468` first.
<!-- task_key=red_team_audit:15pgdh_CHEMBL19136 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL19136` (`15pgdh_CHEMBL19136`)
- **Off-Target Selectivity Hurdle**: Crisp MD stability (`1.493 A`, `100%` persistence, `-10.362 kcal/mol`), **however** live ChEMBL confirms **`CysLT1 receptor Ki = 275.0 nM`** (`88–90%` guinea-pig leukotriene inhibition) within a rich leukotriene series (`CHEMBL18816` `95.5%`, `CHEMBL18405`/`18597` `81.6%`, `CHEMBL18177` `80.9%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Must measure recombinant `15-PGDH` `IC50` (`<50 nM` target for `CysLT1` selectivity) + `CYP2C8`/`2C9` acid-isostere inhibition check.
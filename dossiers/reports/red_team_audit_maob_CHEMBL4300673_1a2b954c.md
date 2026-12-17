<!-- task_key=red_team_audit:maob_CHEMBL4300673 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_CHEMBL4300673`
- **Borderline Lipophilicity & Missing MD**: Strong score (`-11.646 kcal/mol`), `AChE IC50 = 9,130 nM` (`4` analogs `78.3–100%`), **but** `ALogP = 4.98`, very low `PSA = 20.31 A^2`, & `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` MD on `MAO-B`, human **`MAO-B` vs `MAO-A` selectivity**, & kinetic solubility.
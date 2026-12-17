<!-- task_key=red_team_audit:maob_CHEMBL108653 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_CHEMBL108653`
- **Clean Safety Profile vs Missing MD**: `Ro5 = 0` (`ALogP 4.22`, `PSA 58.20 A^2`, `0` alerts), clean `HIV-1 IN > 100 uM` & `Pol iota 89.1 uM` (`CHEMBL1893749` `72.5%`, `1880168` `71.8%`), **but** `md_verdict = None` on `MAO-B`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` MD stability & human `MAO-B` vs `MAO-A` Amplex Red `IC50`.
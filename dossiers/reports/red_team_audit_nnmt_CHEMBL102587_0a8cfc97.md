<!-- task_key=red_team_audit:nnmt_CHEMBL102587 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL102587`
- **Polar Drug-Like Profile vs Data Gap**: High polarity (`ALogP = 1.21`, `PSA = 99.52 A^2`, `Ro5 = 0`, `0` alerts, `0` ChEMBL `>=70%` hits, rat activity `0–62%`), **but** `md_verdict = None` and lacks enzymatic `NNMT` potency.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue `50 ns` OpenMM MD on `NNMT` & recombinant `NNMT` `IC50` (+ `PNMT`/`COMT` selectivity).
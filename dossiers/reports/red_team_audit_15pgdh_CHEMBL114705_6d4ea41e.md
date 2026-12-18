<!-- task_key=red_team_audit:15pgdh_CHEMBL114705 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL114705`
- **Hepatic LDLR & Lipophilicity Margin**: `Ro5 = 0` (`ALogP = 4.94` borderline, `PSA 71.09 A^2`), **`LDLR EC50 = 1,200 nM` (`HepG2 83%`)** (`3` analogs `72.9–78.6%`), & `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` MD, `pH 7.4` solubility, & `15-PGDH IC50 < 120 nM` (`>10x` over `LDLR`).
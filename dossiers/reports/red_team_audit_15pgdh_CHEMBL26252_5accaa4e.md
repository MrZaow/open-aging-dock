<!-- task_key=red_team_audit:15pgdh_CHEMBL26252 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL26252`
- **Balanced Properties & GPCR Check**: Peripheral-leaning `ALogP = 3.84`, `PSA = 101.30 A^2`, `Ro5 = 0`, `0` alerts, `0.891 A` MD (`-10.094 kcal/mol`), **however** live ChEMBL flags **`Endothelin-1 receptor IC50 = 880.0 nM`** (`CHEMBL30199` `78.4%`, `CHEMBL416026` `73.1%`, `CHEMBL27370` `72.0%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Must verify human `15-PGDH IC50 << 88 nM` (`>10x` selectivity over `ET-A/ET-B` vasoactive/teratogenic signaling).
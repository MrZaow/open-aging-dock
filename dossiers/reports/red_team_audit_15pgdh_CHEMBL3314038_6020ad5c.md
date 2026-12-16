<!-- task_key=red_team_audit:15pgdh_CHEMBL3314038 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL3314038`
- **Immunomodulatory Nuclear Receptor Liability**: Holds `1.426 A` MD (`QED = 0.7453`, `ALogP = 3.66`, `PSA = 66.56 A^2`, `CID 72194571`), **however** suppresses `IL-17A/IL-17F` via **`Nuclear receptor ROR-gamma (RORc) EC50 < 10,000 nM`** (`CHEMBL5774992` `78.4%`) from the known `HFIP`-indoline `RORc` inverse agonist class.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `RORc` `IC50` (`>100x` margin required vs `15-PGDH`).
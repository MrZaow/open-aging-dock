<!-- task_key=red_team_audit:15pgdh_CHEMBL58786 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL58786`
- **Target Family & Solubility Check**: Clean `1.036 A` MD (`-10.628 kcal/mol`, `QED = 0.7315`, `CHEMBL58714` `71.2%`; `CID 135987661`), **but** carries `Ro5 = 1` (`ALogP = 5.03`, `PSA = 36.36 A^2`) and derives from **`ER-alpha / ER-beta` `[3H]estradiol` displacement assays** (with qualitative records only).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify `ERalpha/ERbeta` `IC50` (`>1 uM` cutoff) and kinetic aqueous solubility alongside `15-PGDH`.
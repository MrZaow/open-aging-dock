<!-- task_key=deep_red_team:15pgdh_CHEMBL25730 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_CHEMBL25730` (`CID 10021240`)
- **Close-Analog & Off-Target Profile (`CHEMBL1128709`, `CHEMBL1127313`)**: `4-(benzylamino)-N-(3,4-dimethyl-1,2-oxazol-5-yl)benzenesulfonamide` (`STABLE_BINDER 2.821 A`, `-35.94 kcal/mol`, `NAD302_A`/`GLN148_A`) is an acidic sulfisoxazole-like sulfonamide (`pKa ~5-6`, `ALogP 3.70`, `TPSA 84.23 A^2`, `QED 0.70`) showing only weak **`Endothelin-1 receptor` binding (`IC50 = 9,800 nM`, functional `Kb = 100,000 nM`)** — ~2x weaker than its 71.7% N-ethyl comparator `CHEMBL30078` (`5,000 nM`, `QED 0.89`).
- **Optimization Vector**: Combine `3,4-dimethylisoxazol-5-amine` selectivity with amide replacement of `-NHCH2Ph` (`N-benzyl` CYP soft spot) and test vs `CHEMBL30078` (`ALogP 2.52`).
- **Conclusion (`CONFIRMED`)**: Clean sulfisoxazole core; advance to `15-PGDH IC50` & `ETA/ETB` margin check.
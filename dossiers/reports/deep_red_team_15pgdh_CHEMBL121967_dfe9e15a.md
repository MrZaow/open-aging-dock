<!-- task_key=deep_red_team:15pgdh_CHEMBL121967 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_CHEMBL121967` (`CID 10568740`)
- **MD Instability & Close-Analog Dopamine Cliff (`CHEMBL1132384`)**: Despite `-10.765 kcal/mol` docking, OpenMM MD shows **`MARGINAL_BINDER` (`RMSD = 4.413 A`)**. While parent `CHEMBL121967` shows `D4 dopamine Ki = 2,700 nM`, shortening the linker to phenylpiperazine **`CHEMBL122140` (`80.5%`) hits `D4 Ki = 27.0 nM`** and piperidine **`CHEMBL333983` hits `D4 = 19.0 nM` / `D2 = 91.0 nM`**!
- **Safety Watchout**: Basic aryl-methyl-benzylpiperazine connected to a flat coumarin (`ALogP 3.11`, `TPSA 36.69`) is a classic `hERG` & CNS dopaminergic motif.
- **Conclusion (`DOWNGRADE_RISK`)**: Unstable MD (`4.413 A`) plus proximal `19-27 nM` D4/hERG liability; prefer non-basic `4-hydroxypyrone` or `quinolone` scaffolds (`1.04-1.69 A` RMSD).
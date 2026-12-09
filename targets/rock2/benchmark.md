# Blind Benchmark: `rock2` (Rho-associated protein kinase 2 (ROCK2))

- **Docked**: 20 diverse ChEMBL actives vs 38 matched decoys
- **Ensemble Mean AUROC**: **0.7605** (Mann-Whitney $p = 6.17e-04$)
- **EF5% / EF10%**: 1.93x (2 hits) / 1.45x (3 hits)
- **Medians**: Actives `-9.23 kcal/mol` vs Decoys `-8.41 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-9.83 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `8X92` | 0.7671 | 1.45x |
| `7JNT` | 0.7434 | 1.93x |

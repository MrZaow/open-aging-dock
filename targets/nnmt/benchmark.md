# Blind Benchmark: `nnmt` (Nicotinamide N-methyltransferase (NNMT))

- **Docked**: 10 diverse ChEMBL actives vs 25 matched decoys
- **Ensemble Mean AUROC**: **0.8320** (Mann-Whitney $p = 1.30e-03$)
- **EF5% / EF10%**: 3.50x (2 hits) / 3.50x (4 hits)
- **Medians**: Actives `-8.12 kcal/mol` vs Decoys `-4.7 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-8.45 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `9GVW` | 0.8400 | 3.50x |
| `9GVM` | 0.8200 | 3.50x |

# Blind Benchmark: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3))

- **Docked**: 20 diverse ChEMBL actives vs 39 matched decoys
- **Ensemble Mean AUROC**: **0.7192** (Mann-Whitney $p = 3.16e-03$)
- **EF5% / EF10%**: 1.97x (2 hits) / 1.97x (4 hits)
- **Medians**: Actives `-8.69 kcal/mol` vs Decoys `-8.21 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-9.24 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `7ALV` | 0.6692 | 0.98x |
| `7PZC` | 0.7295 | 2.46x |

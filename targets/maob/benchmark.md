# Blind Benchmark: `maob` (Monoamine oxidase B (MAO-B))

- **Docked**: 20 diverse ChEMBL actives vs 40 matched decoys
- **Ensemble Mean AUROC**: **0.8550** (Mann-Whitney $p = 4.38e-06$)
- **EF5% / EF10%**: 3.00x (3 hits) / 2.50x (5 hits)
- **Medians**: Actives `-10.48 kcal/mol` vs Decoys `-8.38 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-11.28 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `2V5Z` | 0.8762 | 2.50x |
| `9FJT` | 0.8269 | 2.50x |

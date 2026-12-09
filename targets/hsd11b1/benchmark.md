# Blind Benchmark: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1 (11β-HSD1))

- **Docked**: 15 diverse ChEMBL actives vs 32 matched decoys
- **Ensemble Mean AUROC**: **0.8500** (Mann-Whitney $p = 6.60e-05$)
- **EF5% / EF10%**: 3.13x (2 hits) / 2.51x (4 hits)
- **Medians**: Actives `-10.08 kcal/mol` vs Decoys `-8.45 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-10.24 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `3TFQ` | 0.7167 | 1.25x |
| `2RBE` | 0.8417 | 3.13x |

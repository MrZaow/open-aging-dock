# Blind Benchmark: `sirt2` (NAD-dependent protein deacetylase sirtuin-2 (SIRT2))

- **Docked**: 12 diverse ChEMBL actives vs 36 matched decoys
- **Ensemble Mean AUROC**: **0.6921** (Mann-Whitney $p = 2.47e-02$)
- **EF5% / EF10%**: 2.00x (1 hits) / 1.60x (2 hits)
- **Medians**: Actives `-9.68 kcal/mol` vs Decoys `-9.16 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-10.9 kcal/mol`
- **Gate Passed**: `False`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `4RMG` | 0.7014 | 1.60x |
| `5DY4` | 0.6782 | 1.60x |

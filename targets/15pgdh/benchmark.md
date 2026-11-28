# Blind Benchmark: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH))

- **Docked**: 20 diverse ChEMBL actives vs 39 matched decoys
- **Ensemble Mean AUROC**: **0.7679** (Mann-Whitney $p = 4.21e-04$)
- **EF5% / EF10%**: 1.97x (2 hits) / 1.97x (4 hits)
- **Medians**: Actives `-9.36 kcal/mol` vs Decoys `-8.32 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-9.74 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `9PFL` | 0.7846 | 2.46x |
| `9PFM` | 0.7064 | 1.97x |

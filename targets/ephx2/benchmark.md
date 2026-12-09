# Blind Benchmark: `ephx2` (Soluble epoxide hydrolase (sEH / EPHX2))

- **Docked**: 11 diverse ChEMBL actives vs 33 matched decoys
- **Ensemble Mean AUROC**: **0.7658** (Mann-Whitney $p = 4.63e-03$)
- **EF5% / EF10%**: 2.00x (1 hits) / 3.00x (3 hits)
- **Medians**: Actives `-10.38 kcal/mol` vs Decoys `-9.78 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-11.07 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `8QZD` | 0.7741 | 3.00x |
| `8S77` | 0.7025 | 3.00x |

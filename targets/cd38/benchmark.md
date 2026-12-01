# Blind Benchmark: `cd38` (ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (CD38))

- **Docked**: 20 diverse ChEMBL actives vs 39 matched decoys
- **Ensemble Mean AUROC**: **0.7128** (Mann-Whitney $p = 4.02e-03$)
- **EF5% / EF10%**: 2.95x (3 hits) / 2.46x (5 hits)
- **Medians**: Actives `-9.85 kcal/mol` vs Decoys `-9.05 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-10.48 kcal/mol`
- **Gate Passed**: `True`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `4XJT` | 0.7397 | 1.97x |
| `4XJS` | 0.6603 | 1.97x |

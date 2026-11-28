# Blind Benchmark: `usp7` (Ubiquitin carboxyl-terminal hydrolase 7 (USP7))

- **Docked**: 13 diverse ChEMBL actives vs 39 matched decoys
- **Ensemble Mean AUROC**: **0.5464** (Mann-Whitney $p = 3.13e-01$)
- **EF5% / EF10%**: 1.33x (1 hits) / 1.60x (2 hits)
- **Medians**: Actives `-8.39 kcal/mol` vs Decoys `-8.2 kcal/mol`
- **Calibrated Pearl Cutoff (Q25 of actives)**: `-9.61 kcal/mol`
- **Gate Passed**: `False`

## Per-Conformation
| PDB | AUROC | EF10% |
| :--- | :---: | :---: |
| `5N9T` | 0.5030 | 0.80x |
| `6F5H` | 0.5621 | 1.60x |

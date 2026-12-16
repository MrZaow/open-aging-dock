<!-- task_key=sar_panel:cd38_CHEMBL31645 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `cd38_CHEMBL31645`
**Pocket (`4XJS`, `-10.966 kcal/mol`, `1.141 A`)**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL31645`)** | `O=C(c1ccc2[nH]ccc2n1)N1CCC(N2C(=O)OCc3ccccc32)CC1` | 7-azaindole-6-carboxamide (`OXTR Ki 794 nM`) |
| **`CHEMBL31241` (`69.8%`)** | `O=C(c1ccc2[nH]ccc2c1)N1CCC(N2C(=O)OCc3ccccc32)CC1` | Indole-6-carboxamide testing necessity of `N7` H-bond acceptor near `LYS129_A` |
| **`CHEMBL282577` (`68.3%`)** | `O=C(c1ccc2cc[nH]c2c1)N1CCC(N2C(=O)OCc3ccccc32)CC1` | Indole-5-carboxamide vector shift probing `GLU146_A` H-bond geometry |
| **`6-F` Benzoxazinone** | `O=C(c1ccc2[nH]ccc2n1)N1CCC(N2C(=O)OCc3cc(F)ccc32)CC1` | Blocks metabolic para-hydroxylation while tuning pi-stacking at `TRP189_A` |
| **Neg-Ctrl (`N-Me` aza-indole)** | `Cn1ccc2ccc(C(=O)N3CCC(N4C(=O)OCc5ccccc54)CC3)nc21` | Caps `NH` donor to prove `ASP155/GLU146` H-bond requirement (`>10x` drop expected) |
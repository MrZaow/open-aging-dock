<!-- task_key=sar_panel:15pgdh_CHEMBL28751 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL28751`
**Pocket (`9PFM`, `-10.367 kcal/mol`, `1.368 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL28751`)** | `CC(=O)Nc1ccc2ccc(S(=O)(=O)Nc3onc(C)c3C)cc2c1` | `CID 10383833` (`ET-1R IC50 42 uM`) |
| **`CHEMBL433234` (`93.3%`)** | `CC(=O)Nc1ccc2cc(S(=O)(=O)Nc3onc(C)c3C)ccc2c1` | `2,6` vs `2,7` naphthalene sulfonamide exit vector shift |
| **`CHEMBL283175` (`67.3%`)** | `CC(=O)Nc1ccc2cccc(S(=O)(=O)Nc3onc(C)c3C)c2c1` | `1,7` naphthalene peri-vector probing `LEU139_A`/`MET143_A` |
| **`CHEMBL281427` (`68.0%`)** | `Cc1noc(NS(=O)(=O)c2ccc3ccc(N)cc3c2)c1C` | Free `NH2` metabolic deacetylation check (`potency` vs `Ames`) |
| **Neg-Ctrl (`N-Me` sulfonamide)** | `CC(=O)Nc1ccc2ccc(S(=O)(=O)N(C)c3onc(C)c3C)cc2c1` | Blocks acidic sulfonamide `NH` donor (`pKa`/salt-bridge cliff test) |
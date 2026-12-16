<!-- task_key=sar_panel:cd38_CHEMBL3309698 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `cd38_CHEMBL3309698`
**Pocket (`4XJT`, `-10.701 kcal/mol`, `1.454 A`)**: `GLU146_A, LEU145_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL3309698`)** | `Cc1ccc(S(=O)(=O)n2cc(C[C@@H]3CO[C@H]4CCCC(=O)N34)c3ccccc32)cc1` | `(R,S)` N-tosylindole (`NMDA > 450 uM`) |
| **`CHEMBL3309699` (`67.2%`)** | `Cn1cc(C[C@@H]2CO[C@H]3CCCC(=O)N23)c2ccccc21` | `N-Me` removes `N-tosyl` aryl sulfonamide (`MW 284.36`, `ALogP 2.46`) to test sulfonyl oxygen anchoring |
| **4-F-Benzenesulfonyl** | `O=C1CCC[C@H]2OC[C@@H](Cn3cc(c4ccccc43)S(=O)(=O)c3ccc(F)cc3)N12` | Wait: blocks `p-Me` benzylic `CYP` oxidation (`F` metabolic block) |
| **N-Mesyl (`ALogP` drop)** | `CS(=O)(=O)n1cc(C[C@@H]2CO[C@H]3CCCC(=O)N23)c2ccccc21` | Small `N-SO2Me` cuts lipophilicity while retaining sulfone acceptors |
| **Neg-Ctrl (`CHEMBL370215` `60.9%`)** | `Cc1ccc(S(=O)(=O)n2cc(C[C@@H]3CCCN3C)c3ccccc32)cc1` | Open `N-Me` pyrrolidine removing bicyclic lactam-oxazine rigid core |
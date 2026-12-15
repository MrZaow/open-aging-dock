<!-- task_key=sar_panel:hsd11b1_BROAD_04290 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — Tecovirimat (`hsd11b1_BROAD_04290`)
**Pocket Contacts**: `ALA172_A, ALA223_A, GLY216_A, ILE121_A, LEU126_A, LEU171_A, LEU217_A, MET233_A, NDP501_A, SER170_A` (`-10.94 kcal/mol`).

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL1257073`)** | `O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1` | Launched (`CID 16124688`, `CAS 869572-92-9`) |
| **`CHEMBL375768` (`75%` sim)** | `O=C(NN1C(=O)[C@@H]2C3CCC(C4CC43)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1` | Saturated tricyclononane cage testing `C=C` pi-interaction in `LEU171_A`/`MET233_A` |
| **`CHEMBL220610` (`74.4%` sim)** | `O=C(NN1C(=O)[C@@H]2C3C=CC(C4CC43)[C@@H]2C1=O)c1ccc(Br)cc1` | `4-Br` replacing `4-CF3` to decouple `F` dipoles near `NDP501_A` |
| **`CHEMBL485653` / diastereomer** | `O=C(NN1C(=O)C2C3C=CC(C4CC34)C2C1=O)c1ccc(C(F)(F)F)cc1` | Stereochemical check (`exo/endo` cage fit in catalytic cleft) |
| **Neg-Ctrl (`des-CF3` benzoyl)** | `O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccccc1` | Removes `4-CF3` lipophilic anchor to verify potency cliff |
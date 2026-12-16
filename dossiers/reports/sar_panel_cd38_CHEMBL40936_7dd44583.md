<!-- task_key=sar_panel:cd38_CHEMBL40936 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `cd38_CHEMBL40936`
**Pocket (`4XJT`, `-10.563 kcal/mol`, `1.019 A`)**: `ASP156_A, GLU146_A, LEU145_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL40936`)** | `Cc1cc(-c2ccc3c(=O)c(C(N)=O)cn(-c4ccc(F)cc4)c3c2)on1` | 3-methylisoxazole + 4-F-Ph (`mouse MTD > 200 mg/kg`) |
| **`CHEMBL42058` (`70.0%`)** | `Cc1cc(-c2ccc3c(=O)c(C(N)=O)cn(-c4ccc(F)cc4)c3c2)sn1` | `O->S` isothiazole swap probing `NA7402`/`TRP125_A` pi-electronics |
| **`CHEMBL41953` (`66.1%`)** | `CCn1cc(C(N)=O)c(=O)c2ccc(-c3cc(C)no3)cc21` | `N-Et` replacing `N-(4-F-Ph)` to map hydrophobic subpocket need & lower aromatic rings (`4->3`) |
| **`CHEMBL41434` (`65.5%`)** | `NC(=O)c1cn(-c2ccc(F)cc2)c2cc(-c3ccncc3)ccc2c1=O` | `4-pyridyl` swap testing basic H-bond acceptor near `LYS129_A`/`THR221_A` |
| **Neg-Ctrl (`CHEMBL41645` Ph)** | `NC(=O)c1cn(-c2ccc(F)cc2)c2cc(-c3ccccc3)ccc2c1=O` | Removes isoxazole heteroatoms completely (`H-bond/dipole` cliff test) |
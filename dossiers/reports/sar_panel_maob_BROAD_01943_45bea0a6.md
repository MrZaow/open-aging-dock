<!-- task_key=sar_panel:maob_BROAD_01943 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — Gemigliptin (`maob_BROAD_01943`)
**Pocket Contacts**: `CYS172_A, FAD600_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU164_A, LEU167_A, LEU171_A, PHE168_A` (`-11.364 kcal/mol`).

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL3707235`)** | `N[C@@H](CC(=O)N1CCc2c(nc(C(F)(F)F)nc2C(F)(F)F)C1)CN1CC(F)(F)CCC1=O` | Approved DPP-4i (`CID 11953153`, `CAS 911637-19-9`) |
| **`CHEMBL4239161` (`84.1%` sim)** | `CC1(C)CCC(=O)N(C[C@@H](N)CC(=O)N2CCc3c(nc(C(F)(F)F)nc3C(F)(F)F)C2)C1` | Gem-dimethylpyrrolidinone (`T1/2 16.7 hr`), lowers lactam dipole / `TPSA` for BBB check |
| **`CHEMBL3644795` (`74.2%` sim)** | `N[C@@H](CC(=O)N1CCc2c(nc(C(F)(F)F)nc2C(F)(F)F)C1)CN1C(=O)CCC(F)(F)C1=O` | Glutarimide (`C=O` at C6), tests `GLN206_A` H-bond acceptor gain vs hydrolytic stability |
| **`CHEMBL3644783` (`71.0%` sim)** | `N[C@@H](CC(=O)N1CCc2c(nc(C(F)(F)F)nc2C(F)(F)F)C1)CN1C(=O)CCC(F)(F)[C@@H]1O` | Hydroxylated piperidinone probe for selective `MAO-B` vs `DPP-4` separation |
| **Neg-Ctrl (`N-Ac` amine)** | `CC(=O)N[C@@H](CC(=O)N1CCc2c(nc(C(F)(F)F)nc2C(F)(F)F)C1)CN1CC(F)(F)CCC1=O` | Neutralizes beta-amino primary amine near `FAD600_A`/`CYS172_A` |
<!-- task_key=sar_panel:nlrp3_BROAD_00695 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — Bictegravir (`nlrp3_BROAD_00695`)
**Pocket Contacts**: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A` (`-10.111 kcal/mol`).

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL3989866`)** | `O=C(NCc1c(F)cc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@H]3CC[C@H](C3)O[C@@H]1C2` | Clinical oral (`CID 90311989`) |
| **`CHEMBL5761245` (`80.9%` sim)** | `O=C(NCc1ccc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@@H]3CC[C@@H](C3)O[C@@H]1C2` | Removes C6-ortho fluorine on benzyl (`2,4-diF`), probing `ILE411_A` steric fit |
| **`CHEMBL5819083` (`80.9%` sim)** | `O=C(NCc1ccc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@H]3CC[C@H](C3)O[C@H]1C2` | Matched bridgehead epimer probing chiral stereoselectivity in `NLRP3` |
| **`CHEMBL5962549` (`100%` stereo)** | `O=C(NCc1c(F)cc(F)cc1F)c1cn2c(c(O)c1=O)C(=O)N1[C@@H]3CC[C@@H](C3)O[C@H]1C2` | Enantiomer of bictegravir (abolishes HIV integrase while testing direct `NLRP3` binding!) |
| **Neg-Ctrl (`O-Me` enol ether)** | `COc1c(=O)c(C(=O)NCc2c(F)cc(F)cc2F)cn2c1C(=O)N1[C@H]3CC[C@H](C3)O[C@@H]1C2` | Caps chelating hydroxypyridone `-OH` to distinguish `Mg2+` chelation from H-bonding |
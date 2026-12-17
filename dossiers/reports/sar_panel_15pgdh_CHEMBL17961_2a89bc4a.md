<!-- task_key=sar_panel:15pgdh_CHEMBL17961 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL17961`
**Pocket (`9PFL`, `1.842 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL17961`)** | `O=S(=O)(NCCc1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F` | `C2` triflamide (`CID 14302397`, `ALogP 3.80`) |
| **`CHEMBL17344` (`67.9%`)** | `O=S(=O)(Nc1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F` | `C0` anilide-triflamide (`pKa ~4-5`, stronger anionic dipole near `GLN148_A`) |
| **`CHEMBL66961` (`65.6%`)** | `O=S(=O)(NCC(O)c1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F` | Benzylic `-OH` probing `ASN95_A` H-bond & cutting `ALogP` |
| **`CHEMBL81164` (`59.6%`)** | `O=C(O)CCc1cccc(OCc2ccc3ccccc3n2)c1` | Classical `-COOH` bioisostere benchmarking triflamide vs carboxylate |
| **Neg-Ctrl (`N-Me` triflamide)** | `CN(CCc1cccc(OCc2ccc3ccccc3n2)c1)S(=O)(=O)C(F)(F)F` | Blocks acidic triflamide `NH` proton (`H-bond/pKa` cliff test) |
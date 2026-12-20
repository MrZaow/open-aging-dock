<!-- task_key=sar_panel:15pgdh_CHEMBL14437 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL14437`
- **Parent**: `CHEMBL14437` (`PubChem CID 54681477`) | Consensus `-9.888 kcal/mol` | MD RMSD `1.508 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- **Catalog Coverage**: All 5 analogs are direct ChEMBL `/similarity/{parent}/70.json` hits (`72.3%–80.0%`) with verified PubChem CIDs.

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL14437`)** | `CID 54681477` | `100.0%` | `CC1=CC(=CC(=C1O)C)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` | `MW 354.4`, `TPSA 92.1`, `XLogP 4.4` | Reference lead (`-9.888 kcal/mol`, `1.508 A`, `STABLE_BINDER`) |
| **`CHEMBL14751`** | `CID 54681274` | `80.0%` | `CC1=CC(=CC(=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O)C` | `MW 338.4`, `TPSA 71.8`, `XLogP 4.7` | ChEMBL/PubChem-Indexed; 3,5-Dimethylphenyl (removes 4'-OH, -20.3 A^2 TPSA); tests phenolic H-bond vs dimethyl hydrophobic packing in `ILE190_A`/`ILE210_A` |
| **`CHEMBL14931`** | `CID 54681193` | `76.1%` | `CC1=CC=C(C=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` | `MW 324.4`, `TPSA 71.8`, `XLogP 4.4` | ChEMBL/PubChem-Indexed; 4'-Methylphenyl; strips 4'-OH and one ortho-Me |
| **`CHEMBL14792`** | `CID 54681484` | `72.9%` | `CC1=CC(=CC=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` | `MW 324.4`, `TPSA 71.8`, `XLogP 4.4` | ChEMBL/PubChem-Indexed; 3'-Methylphenyl; maps meta-Me occupancy in `LEU191_A`/`ILE210_A` |
| **`CHEMBL14298`** | `CID 54681498` | `72.5%` | `CC1=C(C=CC(=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O)OC` | `MW 354.4`, `TPSA 81.1`, `XLogP 4.3` | ChEMBL/PubChem-Indexed; 4'-Methoxy-3'-methylphenyl; converts 4'-OH HBD into HBA (TPSA 81.1) |
| **`CHEMBL14262`** | `CID 54681367` | `72.3%` | `CC1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `MW 324.4`, `TPSA 71.8`, `XLogP 4.4` | ChEMBL/PubChem-Indexed; 4-Methylbenzylthio + 6-phenyl; probes `MET143_A`/`MET213_A`/`LEU139_A` tolerance on the benzylthio vector |
| **Neg-Ctrl (4-`O`-Methyl pyran-2-one enol ether)** | `Hypothetical` | `Designed` | `Cc1cc(-c2cc(OC)c(SCc3ccccc3)c(=O)o2)cc(C)c1O` | `Structure-Activity Control` | Caps the acidic C4-OH pyran-2-one enol as a methyl ether, disrupting polar anchoring to `GLN148_A`, `GLY184_A`, and `ALA140_A` while leaving the 3,5-dimethyl-4-hydroxyphenyl and 3-benzylthio groups unchanged. |

### Structure-Activity Negative Control
4-`O`-Methyl pyran-2-one enol ether (`Cc1cc(-c2cc(OC)c(SCc3ccccc3)c(=O)o2)cc(C)c1O`): Caps the acidic C4-OH pyran-2-one enol as a methyl ether, disrupting polar anchoring to `GLN148_A`, `GLY184_A`, and `ALA140_A` while leaving the 3,5-dimethyl-4-hydroxyphenyl and 3-benzylthio groups unchanged.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Evaluate in the `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`; note ChEMBL HIV-1 protease IC50 = 250 nM baseline). **Predicted potency cliff**: >=20-fold IC50 loss on the 4-`O`-methyl pyranone negative control (`GLN148_A`/`GLY184_A` enol cliff), plus >=4-fold separation between `CHEMBL14751` (`3,5-Me2`, 80.0%) and `CHEMBL14298` (`4'-OMe`, 72.5%) resolving whether the 4'-OH donor drives potency.

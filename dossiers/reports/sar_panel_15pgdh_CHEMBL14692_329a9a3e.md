<!-- task_key=sar_panel:15pgdh_CHEMBL14692 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL14692`
- **Parent**: `CHEMBL14692` (`PubChem CID 54681234`) | Consensus `-9.933 kcal/mol` | MD RMSD `1.421 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Coverage**: ChEMBL `/similarity/{parent}/70.json` yielded 3 close analogs (`>=70%`: `CHEMBL14930`, `CHEMBL15182`, `CHEMBL14620`), supplemented to 5 from `/68.8%` (`CHEMBL14759`, `CHEMBL277060`).

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL14692`)** | `CID 54681234` | `100.0%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=C(C=C3)O)O` | `MW 326.4`, `TPSA 92.1`, `XLogP 3.6` | Reference lead (`-9.933 kcal/mol`, `1.421 A`, `STABLE_BINDER`) |
| **`CHEMBL14930`** | `CID 54689059` | `86.8%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `MW 310.4`, `TPSA 71.8`, `XLogP 4` | ChEMBL/PubChem-Indexed; Removes 4'-OH (-20.3 A^2 TPSA, +0.4 XLogP); isolates para-OH H-bonding near `GLN148_A`/`GLY184_A`/`NAD302_A` |
| **`CHEMBL15182`** | `CID 54681505` | `76.7%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)O)O` | `MW 326.4`, `TPSA 92.1`, `XLogP 3.6` | ChEMBL/PubChem-Indexed; Shifts phenolic OH from 4'-para to 3'-meta; maps H-bond donor geometry in `ILE190_A`/`PHE185_A` |
| **`CHEMBL14620`** | `CID 54681395` | `70.5%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3O)O` | `MW 326.4`, `TPSA 92.1`, `XLogP 3.6` | ChEMBL/PubChem-Indexed; Shifts phenolic OH to 2'-ortho; introduces biaryl dihedral twist & internal H-bond |
| **`CHEMBL14759`** | `CID 54681222` | `69.6%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)Cl)O` | `MW 344.8`, `TPSA 71.8`, `XLogP 4.6` | ChEMBL/PubChem-Indexed; 3'-Cl replaces 4'-OH (+1.0 XLogP); probes halogen/lipophilic fit in `ILE190_A`/`ILE194_A`/`PHE185_A` |
| **`CHEMBL277060`** | `CID 54681179` | `68.8%` | `C1OC2=C(O1)C=C(C=C2)C3=CC(=C(C(=O)O3)SCC4=CC=CC=C4)O` | `MW 354.4`, `TPSA 90.3`, `XLogP 3.8` | ChEMBL/PubChem-Indexed; 3,4-Methylenedioxy HBA cap replacing 4'-OH HBD (TPSA 90.3, XLogP 3.8) |
| **Neg-Ctrl (4-`O`-Methyl pyran-2-one enol ether)** | `Hypothetical` | `Designed` | `COc1cc(-c2ccc(O)cc2)oc(=O)c1SCc1ccccc1` | `Structure-Activity Control` | Methylates the acidic C4-OH enol on the pyran-2-one core, blocking key polar/ionic anchoring to `GLN148_A`, `GLY184_A`, and `NAD302_A` while keeping the 6-(4-hydroxyphenyl) and 3-benzylthio substituents intact. |

### Structure-Activity Negative Control
4-`O`-Methyl pyran-2-one enol ether (`COc1cc(-c2ccc(O)cc2)oc(=O)c1SCc1ccccc1`): Methylates the acidic C4-OH enol on the pyran-2-one core, blocking key polar/ionic anchoring to `GLN148_A`, `GLY184_A`, and `NAD302_A` while keeping the 6-(4-hydroxyphenyl) and 3-benzylthio substituents intact.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Test in the `15-PGDH` fluorometric NADH/PGE2 enzyme panel (`10 nM–50 uM`; note ChEMBL HIV-1 protease IC50 = 690 nM off-target baseline). **Predicted potency cliff**: >=20-fold IC50 loss on the 4-`O`-methyl enol ether negative control, plus >=5-fold SAR separation across the phenolic scan `4'-OH (parent) vs 3'-OH (CHEMBL15182, 76.7%) vs 2'-OH (CHEMBL14620, 70.5%) vs des-OH (CHEMBL14930, 86.8%)`.

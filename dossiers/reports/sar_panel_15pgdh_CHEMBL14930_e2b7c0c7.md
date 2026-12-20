<!-- task_key=sar_panel:15pgdh_CHEMBL14930 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL14930`
- **Parent**: `CHEMBL14930` (`PubChem CID 54689059`) | Consensus `-9.949 kcal/mol` | MD RMSD `1.552 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Coverage**: All 5 analogs are direct ChEMBL `/similarity/{parent}/70.json` hits (`72.7%–86.8%`) with verified PubChem CIDs.

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL14930`)** | `CID 54689059` | `100.0%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `MW 310.4`, `TPSA 71.8`, `XLogP 4` | Reference lead (`-9.949 kcal/mol`, `1.552 A`, `STABLE_BINDER`) |
| **`CHEMBL14692`** | `CID 54681234` | `86.8%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=C(C=C3)O)O` | `MW 326.4`, `TPSA 92.1`, `XLogP 3.6` | ChEMBL/PubChem-Indexed; Adds 4'-OH (+20.3 A^2 TPSA, -0.4 XLogP); tests para-HBD engagement |
| **`CHEMBL15182`** | `CID 54681505` | `82.5%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)O)O` | `MW 326.4`, `TPSA 92.1`, `XLogP 3.6` | ChEMBL/PubChem-Indexed; Adds 3'-OH; probes meta-HBD vector in `ILE190_A`/`PHE185_A` |
| **`CHEMBL14759`** | `CID 54681222` | `78.6%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)Cl)O` | `MW 344.8`, `TPSA 71.8`, `XLogP 4.6` | ChEMBL/PubChem-Indexed; Adds 3'-Cl (+0.6 XLogP); probes halogen/lipophilic gain in `ILE190_A`/`ILE194_A`/`PHE185_A` |
| **`CHEMBL278499`** | `CID 54681396` | `73.3%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)C(F)(F)F)O` | `MW 378.4`, `TPSA 71.8`, `XLogP 4.9` | ChEMBL/PubChem-Indexed; Adds 3'-CF3 (+0.9 XLogP); tests meta-CF3 volume & EWG electronics |
| **`CHEMBL274046`** | `CID 54718673` | `72.7%` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC(=C3)C(F)(F)F)C(F)(F)F)O` | `MW 446.4`, `TPSA 71.8`, `XLogP 5.8` | ChEMBL/PubChem-Indexed; 3',5'-Bis(CF3) (+1.8 XLogP); probes upper steric/lipophilic limit of `ILE190_A`/`ILE194_A`/`LEU191_A` |
| **Neg-Ctrl (4-`O`-Methyl pyran-2-one enol ether)** | `Hypothetical` | `Designed` | `COc1cc(-c2ccccc2)oc(=O)c1SCc1ccccc1` | `Structure-Activity Control` | Methylates the acidic C4-OH enol on the pyran-2-one ring, eliminating H-bonding/ionic contact with `GLN148_A`, `GLY184_A`, and `NAD302_A` while preserving the unsubstituted 6-phenyl and 3-benzylthio arms. |

### Structure-Activity Negative Control
4-`O`-Methyl pyran-2-one enol ether (`COc1cc(-c2ccccc2)oc(=O)c1SCc1ccccc1`): Methylates the acidic C4-OH enol on the pyran-2-one ring, eliminating H-bonding/ionic contact with `GLN148_A`, `GLY184_A`, and `NAD302_A` while preserving the unsubstituted 6-phenyl and 3-benzylthio arms.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Profile in the `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`; note parent ChEMBL HIV-1 protease IC50 = 1.7 uM). **Predicted potency cliff**: >=20-fold IC50 loss on the 4-`O`-methyl enol ether negative control, alongside a monotonic meta-substituent SAR cliff across `H (parent) -> 3'-OH (CHEMBL15182) -> 3'-Cl (CHEMBL14759) -> 3'-CF3 (CHEMBL278499) -> 3',5'-di-CF3 (CHEMBL274046)` mapping `ILE190_A`/`PHE185_A`.

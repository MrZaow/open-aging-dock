<!-- task_key=sar_panel:15pgdh_CHEMBL123764 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL123764`
- **Parent**: `CHEMBL123764` (`PubChem CID 44346664`) | Consensus `-10.383 kcal/mol` | MD RMSD `1.491 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- **Catalog Coverage**: All 5 analogs are direct ChEMBL `/similarity/{parent}/70.json` hits (`70.2%–100.0%` stereoisomeric/matched pairs) with verified PubChem CIDs.

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL123764`)** | `CID 44346664` | `100.0%` | `C1=CC=C2C(=C1)C(=CN2)C[C@H]3C(=O)N(C(=O)O3)CC4=CC(=CC=C4)C(F)(F)F` | `MW 388.3`, `TPSA 62.4`, `XLogP 4.2` | Reference lead (`-10.383 kcal/mol`, `1.491 A`, `STABLE_BINDER`) |
| **`CHEMBL367423`** | `CID 10249652` | `100.0%` | `C1=CC=C2C(=C1)C(=CN2)CC3C(=O)N(C(=O)O3)CC4=CC(=CC=C4)C(F)(F)F` | `MW 388.3`, `TPSA 62.4`, `XLogP 4.2` | ChEMBL/PubChem-Indexed; Racemic stereoisomer of `(R)`-parent; directly quantifies C5 chiral eutomer preference |
| **`CHEMBL120844`** | `CID 10027061` | `85.2%` | `C1=CC=C2C(=C1)C(=CN2)C[C@H]3C(=O)N(C(=O)O3)CC4=CC(=CC(=C4)C(F)(F)F)C(F)(F)F` | `MW 456.3`, `TPSA 62.4`, `XLogP 5.1` | ChEMBL/PubChem-Indexed; Chiral 3,5-bis(CF3)benzyl matched pair (+0.9 XLogP); probes `ILE190_A`/`ILE194_A`/`MET213_A` hydrophobic subpocket |
| **`CHEMBL367711`** | `CID 10004190` | `85.2%` | `C1=CC=C2C(=C1)C(=CN2)CC3C(=O)N(C(=O)O3)CC4=CC(=CC(=C4)C(F)(F)F)C(F)(F)F` | `MW 456.3`, `TPSA 62.4`, `XLogP 5.1` | ChEMBL/PubChem-Indexed; Racemic 3,5-bis(CF3)benzyl; pairs with `CHEMBL120844` to cross-verify chiral cliff |
| **`CHEMBL333039`** | `CID 44346675` | `73.6%` | `C1=CC=C(C=C1)CN2C(=O)[C@@H](OC2=O)CC3=CNC4=CC=CC=C43` | `MW 320.3`, `TPSA 62.4`, `XLogP 3.3` | ChEMBL/PubChem-Indexed; Chiral des-CF3 benzyl (-68.0 Da, -0.9 XLogP); isolates 3-CF3 contribution |
| **`CHEMBL444552`** | `CID 10428330` | `70.2%` | `C1=CC=C2C(=C1)C(=CN2)CC3C(=O)N(C(=O)O3)CC4=CC(=CC(=C4)F)F` | `MW 356.3`, `TPSA 62.4`, `XLogP 3.5` | ChEMBL/PubChem-Indexed; 3,5-Difluorobenzyl; tests compact F2 vs bulky CF3 electronics/volume |
| **Neg-Ctrl (`N1`-Methylindole analog)** | `Hypothetical` | `Designed` | `Cn1cc(C[C@@H]2OC(=O)N(Cc3cccc(C(F)(F)F)c3)C2=O)c2ccccc21` | `Structure-Activity Control` | Methylates the indole `NH` hydrogen-bond donor predicted to anchor `GLN148_A`, `GLY184_A`, and `NAD302_A` while preserving the `(R)`-oxazolidine-2,4-dione stereocenter and 3-CF3-benzyl substituent. |

### Structure-Activity Negative Control
`N1`-Methylindole analog (`Cn1cc(C[C@@H]2OC(=O)N(Cc3cccc(C(F)(F)F)c3)C2=O)c2ccccc21`): Methylates the indole `NH` hydrogen-bond donor predicted to anchor `GLN148_A`, `GLY184_A`, and `NAD302_A` while preserving the `(R)`-oxazolidine-2,4-dione stereocenter and 3-CF3-benzyl substituent.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Run a 10-point `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`) plus pH 7.4 buffer stability LC-MS (oxazolidine-2,4-dione hydrolysis check) and NK1R counter-screen (`CHEMBL120844` NK1 IC50 = 25 nM vs parent 2692 nM). **Predicted potency cliff**: >=15-fold IC50 loss for `N1`-methylindole negative control, >=5-fold loss on `des-CF3` `CHEMBL333039` (73.6%), and ~2-fold eutomer advantage over racemate `CHEMBL367423`.

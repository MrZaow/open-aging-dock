<!-- task_key=sar_panel:15pgdh_CHEMBL106488 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL106488`
**Docking & MD**: `consensus = -10.561 kcal/mol`, `md_verdict = STABLE_BINDER` (`RMSD = 1.859 A`).
**15-PGDH Pocket Residues**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
**Parent (`CHEMBL106488`)**: `CID 11731917` | SMILES `CN(CCc1ccccc1)C1CCN(C(=O)c2ccc3c(c2)NC(=O)CC3)CC1` | `MW 391.5` | `TPSA 52.7` | `XLogP 3.1`.
**Retrieval Basis**: ChEMBL `/similarity/{parent}/70.json?limit=25` + PubChem PUG-REST (free-base analogs excluding `.Cl`/oxalate salts).

### 1. Matched Close Analogs (ChEMBL + PubChem PUG-REST)
| ChEMBL ID | PubChem CID | Tanimoto | MW / TPSA / XLogP | Canonical / Isomeric SMILES | Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL1191779` | `CID 11122814` | `86.2%` | `391.5` / `52.7` / `3.1` | `CN(CCc1ccccc1)C1CCN(C(=O)c2ccc3c(c2)CCC(=O)N3)CC1` | 7-carbonyl dihydroquinolin-2(1H)-one regioisomer; flips lactam NH/C=O vector vs `GLN148_A`/`ASN95_A` |
| `CHEMBL1179848` | `CID 10994657` | `77.4%` | `405.5` / `52.7` / `3.4` | `Cc1cc2c(cc1C(=O)N1CCC(N(C)CCc3ccccc3)CC1)CCC(=O)N2` | 6-methyl-7-carbonyl dihydroquinolin-2(1H)-one; ortho-Me twists amide torsion near `ALA140_A`/`LEU139_A` |
| `CHEMBL1191577` | `CID 10972245` | `71.9%` | `405.5` / `52.7` / `3.4` | `Cc1cc(C(=O)N2CCC(N(C)CCc3ccccc3)CC2)cc2c1NC(=O)CC2` | 8-methyl-6-carbonyl dihydroquinolin-2(1H)-one; flanks lactam NH to probe `GLN148_A` H-bond geometry |
| `CHEMBL1196687` | `CID 11134279` | `71.2%` | `421.5` / `61.9` / `3` | `COc1cc2c(cc1C(=O)N1CCC(N(C)CCc3ccccc3)CC1)CCC(=O)N2` | 6-methoxy-7-carbonyl dihydroquinolin-2(1H)-one; `+9.2 A^2` TPSA acceptor probe toward `ASN95_A`/`GLN148_A` |
| `CHEMBL1179847` | `CID 11762949` | `70.8%` | `419.6` / `52.7` / `3.9` | `CCc1cc(C(=O)N2CCC(N(C)CCc3ccccc3)CC2)cc2c1NC(=O)CC2` | 8-ethyl-6-carbonyl dihydroquinolin-2(1H)-one; hydrophobic Et expansion probing `ILE190_A`/`ILE194_A`/`LEU191_A` |

### 2. Matched Negative-Control Analog Hypothesis
- **N1-methyl dihydroquinolin-2-one (`N-Me lactam`)**: `CN(CCc1ccccc1)C1CCN(C(=O)c2ccc3c(c2)N(C)C(=O)CC3)CC1`
- **Mechanistic Basis**: N-methylates the dihydroquinolin-2(1H)-one lactam NH (`HBD: 1 -> 0`), abolishing directional H-bond donation to `GLN148_A` / `ASN95_A` and introducing steric clash at the lactam face.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
- In the **15-PGDH fluorometric NADH/PGE2 enzyme panel** (coupled oxidation of PGE2 + NAD+ to 15-keto-PGE2 + NADH, Ex/Em 340/460 nm), comparing regioisomer `CHEMBL1191779` (86.2%) against `8-Me` (`CHEMBL1191577`, 71.9%) and the `N1-Me` lactam negative control tests whether the lactam NH donor is mandatory for `GLN148_A`/`ASN95_A` anchoring (`>=10-fold` IC50 loss predicted on N-methylation). Simultaneously, `6-OMe` (`CHEMBL1196687`, TPSA 61.9) vs `8-Et` (`CHEMBL1179847`, XLogP 3.9) resolves polar vs hydrophobic tolerance across `ALA140_A`, `LEU139_A`, `ILE190_A`, `ILE194_A`, `MET143_A`, and `MET213_A`.
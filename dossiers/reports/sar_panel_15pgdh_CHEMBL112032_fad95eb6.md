<!-- task_key=sar_panel:15pgdh_CHEMBL112032 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL112032`
- **Parent**: `CHEMBL112032` (`PubChem CID 14977488`) | Consensus `-10.471 kcal/mol` | MD RMSD `1.635 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A`
- **Catalog Coverage**: All 5 analogs are direct ChEMBL `/similarity/{parent}/70.json` hits (`70.7%–82.1%`) with verified PubChem CIDs (`CHEMBL4985722` and `CHEMBL1502026` are PubChem vendor-stocked).

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL112032`)** | `CID 14977488` | `100.0%` | `C1CCC(CC1)(CNC(=O)NC2=CC=CC=C2)C3=CC=CC=C3` | `MW 308.4`, `TPSA 41.1`, `XLogP 4.8` | Reference lead (`-10.471 kcal/mol`, `1.635 A`, `STABLE_BINDER`) |
| **`CHEMBL332474`** | `CID 14977499` | `82.1%` | `C1CCC(CC1)(CNC(=O)NC2=CC=C(C=C2)Cl)C3=CC=CC=C3` | `MW 342.9`, `TPSA 41.1`, `XLogP 5.4` | ChEMBL/PubChem-Indexed; 4-Chlorophenylurea (+0.6 XLogP); probes para-Cl halogen/hydrophobic fit in `PHE185_A`/`MET213_A`/`ILE194_A` |
| **`CHEMBL113493`** | `CID 14977497` | `82.1%` | `CC1=CC=C(C=C1)NC(=O)NCC2(CCCCC2)C3=CC=CC=C3` | `MW 322.4`, `TPSA 41.1`, `XLogP 5.2` | ChEMBL/PubChem-Indexed; 4-Methylphenylurea (+0.4 XLogP); steric/electronic matched pair to 4-Cl `CHEMBL332474` |
| **`CHEMBL264631`** | `CID 14977496` | `76.2%` | `COC1=CC=C(C=C1)NC(=O)NCC2(CCCCC2)C3=CC=CC=C3` | `MW 338.4`, `TPSA 50.4`, `XLogP 4.8` | ChEMBL/PubChem-Indexed; 4-Methoxyphenylurea (+9.3 A^2 TPSA, XLogP 4.8); tests para-HBA tolerance |
| **`CHEMBL4985722`** | `CID 86263804` | `71.4%` | `C1CCC(C1)(CNC(=O)NC2=CC=CC=C2)C3=CSC=C3` | `MW 300.4`, `TPSA 69.4`, `XLogP 3.9` | PubChem Vendor-Indexed; Vendor-stocked cyclopentyl + thiophen-3-yl contraction (-0.9 XLogP, TPSA 69.4); probes `LEU139_A`/`MET143_A` |
| **`CHEMBL1502026`** | `CID 5302242` | `70.7%` | `CN1CCC(CC1)(CNC(=O)NC2=CC=CC=C2)C3=CC=CC=C3` | `MW 323.4`, `TPSA 44.4`, `XLogP 3.2` | PubChem Vendor-Indexed; Vendor-stocked `N`-Me-piperidin-4-yl (-1.6 XLogP); introduces basic amine in `ALA140_A`/`ILE190_A` pocket |
| **Neg-Ctrl (`N,N'`-Dimethylated tertiary urea)** | `Hypothetical` | `Designed` | `CN(CC1(c2ccccc2)CCCCC1)C(=O)N(C)c1ccccc1` | `Structure-Activity Control` | Methylates both central urea `NH` donors (`CONH -> CONMe`), abolishing bidentate H-bonding to `GLN148_A`, `GLY184_A`, and `NAD302_A` while keeping the identical phenylcyclohexylmethyl-phenyl hydrophobic scaffold. |

### Structure-Activity Negative Control
`N,N'`-Dimethylated tertiary urea (`CN(CC1(c2ccccc2)CCCCC1)C(=O)N(C)c1ccccc1`): Methylates both central urea `NH` donors (`CONH -> CONMe`), abolishing bidentate H-bonding to `GLN148_A`, `GLY184_A`, and `NAD302_A` while keeping the identical phenylcyclohexylmethyl-phenyl hydrophobic scaffold.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Test in the `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`; note parent ChEMBL ACAT IC50 = 2.3 uM off-target baseline). **Predicted potency cliff**: >=25-fold IC50 loss upon `N,N'`-dimethylation of the urea (`GLN148_A`/`GLY184_A` bidentate HBD cliff) and >=5-fold divergence between lipophilic `4-Cl` (`CHEMBL332474`, XLogP 5.4) and polar `N`-Me-piperidine (`CHEMBL1502026`, XLogP 3.2).

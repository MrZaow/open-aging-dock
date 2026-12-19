<!-- task_key=sar_panel:15pgdh_CHEMBL120127 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL120127`
- **Parent Lead**: `CHEMBL120127` (`CID 9881023`, `MW 339.3`, `TPSA 38.3`, `XLogP 5`)
- **Docking & MD**: `-10.814 kcal/mol`, MD RMSD `2.619 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL120127`)** | `CID 9881023` | `100.0%` | `COc1ccccc1C(=O)c1ccc(Nc2ccc(F)cc2F)cc1` | 339.3 / 38.3 / 5 | Reference lead (`-10.814 kcal/mol`, `2.619 A`, `STABLE_BINDER`) |
| **`CHEMBL120066`** | `CID 9798194` | `70.2%` | `O=C(c1ccc(Nc2ccc(F)cc2F)cc1)c1ccccc1Cl` | 343.8 / 29.1 / 5.6 | ChEMBL/PubChem-indexed; Swaps 2-OMe for 2-Cl (TPSA 38.3 -> 29.1); tests ortho-OMe HBA near SER138_A/GLN148_A |
| **`CHEMBL419409`** | `CID 10295633` | `64.9%` | `COc1ccc(C#CC(C)(C)N)cc1C(=O)c1ccc(Nc2ccc(F)cc2F)cc1` | 420.4 / 64.4 / 4.8 | ChEMBL/PubChem-indexed; Adds rigid alkyne-amine vector (C#CC(Me)2NH2) toward ILE190_A/ILE210_A |
| **`CHEMBL121508`** | `CID 44346125` | `63.8%` | `COc1ccc(CCC(C)(C)N)cc1C(=O)c1ccc(Nc2ccc(F)cc2F)cc1` | 424.5 / 64.4 / 5.3 | ChEMBL/PubChem-indexed; Saturated flexible analog of CHEMBL419409; compares entropy vs rigid alkyne |
| **`CHEMBL120067`** | `CID 44346322` | `62.1%` | `COc1cc2[nH]c(C)nc2cc1C(=O)c1ccc(Nc2ccc(F)cc2F)cc1` | 393.4 / 67 / 4.9 | ChEMBL/PubChem-indexed; Fused 2-methylbenzimidazole core; introduces rigid HBD/HBA near GLN148_A |
| **`CHEMBL3335194`** | `CID 755265` | `61.7%` | `COc1ccccc1C(=O)Nc1ccc(F)cc1F` | 263.24 / 38.3 / 3.8 | PubChem Vendors (ChemDiv, Molport); Truncates central phenyl (benzamide core, MW 339 -> 263); tests PHE185_A/LEU139_A span |
| **Neg-Ctrl (Des-Carbonyl N-Me Diarylamine)** | `Designed` | `SAR-Ctrl` | `COc1ccccc1Cc1ccc(N(C)c2ccc(F)cc2F)cc1` | — | Reduces the benzophenone C=O to CH2 and N-methylates the diarylamine NH (TPSA 38.3 -> 12.5, HBD 1 -> 0), deleting polar contacts with SER138_A, GLN148_A, and NAD302_A and twisting geometry at GLY184_A/PHE185_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the des-CO/N-Me negative control is predicted to lose >20-fold IC50 vs parent CHEMBL120127, while truncated amide CHEMBL3335194 and 2-Cl swap CHEMBL120066 test whether benzophenone spanning or the 2-OMe oxygen drives potency.
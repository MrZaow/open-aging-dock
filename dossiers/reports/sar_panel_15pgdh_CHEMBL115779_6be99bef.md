<!-- task_key=sar_panel:15pgdh_CHEMBL115779 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL115779`
- **Parent Lead**: `CHEMBL115779` (`CID 10786035`, `MW 380.5`, `TPSA 78.4`, `XLogP 5.1`)
- **Docking & MD**: `-10.378 kcal/mol`, MD RMSD `1.964 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL115779`)** | `CID 10786035` | `100.0%` | `Cc1ccc(C(=O)NCCC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` | 380.5 / 78.4 / 5.1 | Reference lead (`-10.378 kcal/mol`, `1.964 A`, `STABLE_BINDER`) |
| **`CHEMBL115183`** | `CID 10499945` | `71.7%` | `Cc1ccc(C(=O)CCCC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` | 379.5 / 66.4 / 6 | ChEMBL/PubChem-indexed; Replaces CONH with ketone COCH2 (TPSA 78.4 -> 66.4); tests amide HBD at GLN148_A |
| **`CHEMBL419763`** | `CID 9929785` | `67.3%` | `Cc1ccc(NC(=O)CCC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` | 380.5 / 78.4 / 5 | PubChem Vendors (BenchChem); Reverses amide to retro-amide NHCO; flips HBD/HBA vector near ALA140_A/GLY184_A |
| **`CHEMBL325078`** | `CID 10570934` | `65.5%` | `Cc1ccc(NC(=O)CCC2CCCC2)cc1NC(=O)c1ccc(O)cc1` | 366.5 / 78.4 / 4.4 | ChEMBL/PubChem-indexed; Retro-amide + cyclopentyl contraction; probes ILE190_A/LEU191_A hydrophobic fill |
| **`CHEMBL115205`** | `CID 10500851` | `64.9%` | `Cc1ccc(NC(=O)CCCC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` | 394.5 / 78.4 / 5.5 | ChEMBL/PubChem-indexed; Retro-amide + C4 butyl spacer; tests extended reach toward MET213_A |
| **`CHEMBL114248`** | `CID 10643563` | `64.3%` | `Cc1ccc(NC(=O)NCC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` | 381.5 / 90.5 / 4.1 | ChEMBL/PubChem-indexed; Urea isostere (TPSA 78.4 -> 90.5); adds second NH donor near NAD302_A/GLN148_A |
| **Neg-Ctrl (4-OMe / N-Me Amide Cap)** | `Designed` | `SAR-Ctrl` | `COc1ccc(C(=O)Nc2cc(C(=O)N(C)CCC3CCCCC3)ccc2C)cc1` | — | Simultaneously O-methylates the 4-hydroxybenzamide phenol and N-methylates the cyclohexylethylamide NH, removing key H-bond donors to GLN148_A and NAD302_A near ALA140_A/GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the 4-OMe/N-Me negative control is predicted to drop >20-fold in potency vs CHEMBL115779, while ketone CHEMBL115183 vs retro-amide CHEMBL419763 vs urea CHEMBL114248 resolves whether the central amide acts primarily as donor or acceptor at GLN148_A.
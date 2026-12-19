<!-- task_key=sar_panel:15pgdh_CHEMBL14751 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL14751`
- **Parent Lead**: `CHEMBL14751` (`CID 54681274`, `MW 338.4`, `TPSA 71.8`, `XLogP 4.7`)
- **Docking & MD**: `-9.905 kcal/mol`, MD RMSD `1.918 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Source**: ChEMBL `/similarity/{parent}/70.json` + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL14751`)** | `CID 54681274` | `100.0%` | `Cc1cc(C)cc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)c1` | 338.4 / 71.8 / 4.7 | Reference lead (`-9.905 kcal/mol`, `1.918 A`, `STABLE_BINDER`) |
| **`CHEMBL14792`** | `CID 54681484` | `82.2%` | `Cc1cccc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)c1` | 324.4 / 71.8 / 4.4 | ChEMBL/PubChem-indexed; Deletes 5-Me (3-MePh vs 3,5-diMePh); tests hydrophobic fill at ILE190_A/LEU191_A |
| **`CHEMBL14931`** | `CID 54681193` | `81.8%` | `Cc1ccc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)cc1` | 324.4 / 71.8 / 4.4 | ChEMBL/PubChem-indexed; Moves Me to para (4-MePh); probes steric vector toward MET143_A/ILE194_A |
| **`CHEMBL14437`** | `CID 54681477` | `80.0%` | `Cc1cc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)cc(C)c1O` | 354.4 / 92.1 / 4.4 | ChEMBL/PubChem-indexed; Adds 4-OH on 3,5-diMePh; tests H-bond donor/acceptor near GLN148_A/NAD302_A |
| **`CHEMBL14262`** | `CID 54681367` | `77.8%` | `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1` | 324.4 / 71.8 / 4.4 | ChEMBL/PubChem-indexed; Shifts Me onto 4-methylbenzylthio; probes PHE185_A/LEU139_A pi-contact |
| **`CHEMBL15001`** | `CID 54681225` | `74.5%` | `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1` | 324.4 / 71.8 / 4.4 | ChEMBL/PubChem-indexed; Shifts Me onto 3-methylbenzylthio; probes ALA140_A/GLY184_A cleft tolerance |
| **Neg-Ctrl (4-OMe Pyrone Ether)** | `Designed` | `SAR-Ctrl` | `COc1cc(-c2cc(C)cc(C)c2)oc(=O)c1SCc1ccccc1` | — | O-methylates the acidic C4-enol OH into a neutral 4-OMe ether, abolishing H-bond donation/oxyanion anchoring to GLN148_A and NAD302_A while crowding ALA140_A/GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH (ex 340/em 460 nm) + PGE2 turnover panel, the 4-OMe negative control is predicted to lose >20-fold IC50 vs parent CHEMBL14751 (confirming C4-enol necessity at GLN148_A/NAD302_A), while CHEMBL14437 (4-OH) vs CHEMBL14792/CHEMBL14931 (mono-Me) resolves whether polarity or methyl bulk at ILE190_A/MET143_A drives potency.
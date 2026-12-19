<!-- task_key=sar_panel:15pgdh_CHEMBL43052 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL43052`
- **Parent Lead**: `CHEMBL43052` (`CID 10246060`, `MW 330.4`, `TPSA 46.5`, `XLogP 4.9`)
- **Docking & MD**: `-10.459 kcal/mol`, MD RMSD `2.361 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A, THR246_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL43052`)** | `CID 10246060` | `100.0%` | `O=C(O)c1cccc(OCCC2c3ccccc3-c3ccccc32)c1` | 330.4 / 46.5 / 4.9 | Reference lead (`-10.459 kcal/mol`, `2.361 A`, `STABLE_BINDER`) |
| **`CHEMBL296217`** | `CID 10315468` | `89.7%` | `O=C(O)c1cccc(OCCCC2c3ccccc3-c3ccccc32)c1` | 344.4 / 46.5 / 5.2 | ChEMBL/PubChem-indexed; Extends propoxy to butoxy (+1 CH2, C4); probes PHE185_A/ILE210_A linker length |
| **`CHEMBL43492`** | `CID 10021310` | `89.7%` | `O=C(O)c1cccc(OCCCCC2c3ccccc3-c3ccccc32)c1` | 358.4 / 46.5 / 5.8 | ChEMBL/PubChem-indexed; Extends propoxy to pentoxy (+2 CH2, C5); probes deeper MET213_A reach |
| **`CHEMBL296311`** | `CID 10406961` | `87.5%` | `O=C(O)c1cccc(OCCCCCC2c3ccccc3-c3ccccc32)c1` | 372.5 / 46.5 / 6.3 | ChEMBL/PubChem-indexed; Extends propoxy to hexoxy (+3 CH2, C6, XLogP 6.3); tests upper length limit |
| **`CHEMBL47195`** | `CID 9996737` | `73.2%` | `O=C(O)c1ccc(OCCC2c3ccccc3-c3ccccc32)cc1` | 330.4 / 46.5 / 4.9 | ChEMBL/PubChem-indexed; Para-benzoate C3 regioisomer; shifts COOH vector at SER138_A/THR246_A/SER248_A |
| **`CHEMBL42505`** | `CID 10021312` | `67.4%` | `O=C(O)c1ccc(OCCCCC2c3ccccc3-c3ccccc32)cc1` | 358.4 / 46.5 / 5.8 | ChEMBL/PubChem-indexed; Para-benzoate C5 regioisomer; tests para vector with extended alkyl spacer |
| **Neg-Ctrl (Des-COOH 3-Methoxy Ether)** | `Designed` | `SAR-Ctrl` | `COc1cccc(OCCC2c3ccccc3-c3ccccc32)c1` | — | Replaces the 3-carboxylic acid with a neutral 3-methoxy ether (TPSA 46.5 -> 18.5), abolishing the carboxylate H-bond/ionic interaction with SER138_A, GLN148_A, THR246_A, SER248_A, and NAD301_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the des-COOH 3-OMe negative control is predicted to lose >30-fold IC50 vs parent CHEMBL43052, while the C3 -> C4 (CHEMBL296217) -> C5 (CHEMBL43492) -> C6 (CHEMBL296311) series and para isomer CHEMBL47195 define the exact catalytic-site-to-fluorene distance.
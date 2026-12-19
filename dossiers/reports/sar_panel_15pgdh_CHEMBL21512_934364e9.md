<!-- task_key=sar_panel:15pgdh_CHEMBL21512 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL21512`
- **Parent Lead**: `CHEMBL21512` (`CID 44274607`, `MW 322.4`, `TPSA 42.5`, `XLogP 4.5`)
- **Docking & MD**: `-9.925 kcal/mol`, MD RMSD `1.93 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 50% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL21512`)** | `CID 44274607` | `100.0%` | `O=S(=O)(C/C=C/c1ccccc1)Cc1cccc2ccccc12` | 322.4 / 42.5 / 4.5 | Reference lead (`-9.925 kcal/mol`, `1.93 A`, `STABLE_BINDER`) |
| **`CHEMBL280188`** | `CID 44274606` | `54.8%` | `C(=C/c1ccccc1)\CN(C/C=C/c1ccccc1)Cc1cccc2ccccc12` | 389.5 / 3.2 / 7.3 | ChEMBL/PubChem-indexed; Replaces SO2 with tertiary bis-cinnamylamine; probes ILE190_A/ILE210_A steric limit |
| **`CHEMBL630`** | `CID 11369334` | `53.5%` | `C(=C/c1ccccc1)\CNCc1cccc2ccccc12` | 273.4 / 12 / 4.7 | PubChem Vendors (J&H Chemical Co.,ltd, Starshine Chemical); Replaces SO2 with secondary NH (nor-naftifine); swaps HBA for HBD near ASN95_A/GLN148_A |
| **`CHEMBL21238`** | `CID 44457553` | `53.5%` | `C(=C/c1ccccc1)\CSCc1cccc2ccccc12` | 290.4 / 25.3 / 5.8 | ChEMBL/PubChem-indexed; Deoxygenates SO2 to thioether S; isolates sulfone oxygen H-bond contribution |
| **`CHEMBL22110`** | `CID 20141139` | `53.5%` | `C(=C/c1ccccc1)\COCc1cccc2ccccc12` | 274.4 / 9.2 / 5 | ChEMBL/PubChem-indexed; Replaces SO2 with ether O (TPSA 42.5 -> 9.2); tests polar acceptor geometry at GLY184_A |
| **`CHEMBL1200493`** | `CID 5281098` | `51.1%` | `CN(C/C=C/c1ccccc1)Cc1cccc2ccccc12.Cl` | 323.9 / 3.2 / NA | PubChem Vendors (MedChemexpress MCE, AKos Consulting & Solutions); Naftifine HCl tertiary N-Me amine; tests cationic interaction near ASN95_A/GLN147_A |
| **Neg-Ctrl (Des-Sulfone Hydrocarbon)** | `Designed` | `SAR-Ctrl` | `C(=C/c1ccccc1)\CCc1cccc2ccccc12` | — | Replaces the SO2 sulfone linker with an all-carbon CH2CH2 bridge (TPSA 42.5 -> 0), eliminating dual H-bond acceptance with ASN95_A, GLN147_A, GLN148_A, and GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, both the all-carbon des-SO2 negative control and thioether CHEMBL21238 are predicted to show >15-fold IC50 loss vs sulfone CHEMBL21512 if SO2 anchors ASN95_A/GLN148_A; comparison with amine CHEMBL630/CHEMBL1200493 tests whether a protonatable amine compensates.
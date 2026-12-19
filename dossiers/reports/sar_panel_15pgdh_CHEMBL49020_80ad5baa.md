<!-- task_key=sar_panel:15pgdh_CHEMBL49020 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL49020`
- **Parent Lead**: `CHEMBL49020` (`CID 10991220`, `MW 333.4`, `TPSA 65.2`, `XLogP 3.2`)
- **Docking & MD**: `-10.581 kcal/mol`, MD RMSD `1.948 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Source**: ChEMBL `/similarity/{parent}/70.json` + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL49020`)** | `CID 10991220` | `100.0%` | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCc1ccccc1` | 333.4 / 65.2 / 3.2 | Reference lead (`-10.581 kcal/mol`, `1.948 A`, `STABLE_BINDER`) |
| **`CHEMBL52390`** | `CID 10904155` | `87.0%` | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCCc1ccccc1` | 347.4 / 65.2 / 3.6 | ChEMBL/PubChem-indexed; Extends phenethyl to phenpropyl (+1 CH2); probes ILE190_A/LEU191_A hydrophobic reach |
| **`CHEMBL1377843`** | `CID 15288908` | `78.3%` | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1Cc1ccccc1` | 319.4 / 65.2 / 2.7 | PubChem Vendors (Enamine, AKos Consulting & Solutions); Contracts phenethyl to benzyl (-1 CH2); tests PHE185_A/MET143_A subpocket fit |
| **`CHEMBL1486686`** | `CID 4000480` | `72.3%` | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1Cc1ccc(CN2C(=O)NC(Cc3c[nH]c4ccccc34)C2=O)cc1` | 560.6 / 130 / 3.6 | PubChem Vendors (AKos Consulting & Solutions, Enamine); p-Xylylene bis-hydantoin dimer; tests solvent-exit steric tolerance |
| **`CHEMBL433462`** | `CID 10989762` | `71.4%` | `CCCCN1C(=O)NC(Cc2c[nH]c3ccccc23)C1=O` | 285.34 / 65.2 / 2.5 | PubChem Vendors (Chem-Space.com Database, A2B Chem); Replaces phenethyl with n-butyl; isolates phenyl pi-stacking against PHE185_A |
| **`CHEMBL1735551`** | `CID 3000112` | `70.6%` | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCOc1ccccc1` | 349.4 / 74.4 / 2.9 | PubChem Vendors (Enamine, AKos Consulting & Solutions); Inserts phenoxyethyl ether O; probes polar contact near GLN148_A/NAD302_A |
| **Neg-Ctrl (N,N'-Bis-Methyl Hydantoin-Indole)** | `Designed` | `SAR-Ctrl` | `Cn1cc(CC2C(=O)N(CCc3ccccc3)C(=O)N2C)c2ccccc21` | — | Caps both indole NH and hydantoin N1H donors (HBD 2 -> 0), severing bidirectional H-bonds to GLN148_A and NAD302_A while introducing steric clash at ALA140_A/GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the bis-N-methyl negative control is predicted to lose >20-fold IC50 vs parent CHEMBL49020, while the benzyl (CHEMBL1377843) vs phenpropyl (CHEMBL52390) vs n-butyl (CHEMBL433462) series tests a >=5-fold pi-stacking cliff at PHE185_A/LEU191_A.
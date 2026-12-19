<!-- task_key=sar_panel:15pgdh_CHEMBL15182 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL15182`
- **Parent Lead**: `CHEMBL15182` (`CID 54681505`, `MW 326.4`, `TPSA 92.1`, `XLogP 3.6`)
- **Docking & MD**: `-9.998 kcal/mol`, MD RMSD `2.513 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL15182`)** | `CID 54681505` | `100.0%` | `O=c1cc(-c2cccc(O)c2)oc(O)c1SCc1ccccc1` | 326.4 / 92.1 / 3.6 | Reference lead (`-9.998 kcal/mol`, `2.513 A`, `STABLE_BINDER`) |
| **`CHEMBL14930`** | `CID 54689059` | `82.5%` | `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccccc1` | 310.4 / 71.8 / 4 | ChEMBL/PubChem-indexed; Deletes 3'-OH (unsubstituted Ph, PD 150280); isolates meta-OH H-bond value |
| **`CHEMBL14759`** | `CID 54681222` | `77.8%` | `O=c1cc(-c2cccc(Cl)c2)oc(O)c1SCc1ccccc1` | 344.8 / 71.8 / 4.6 | ChEMBL/PubChem-indexed; Swaps 3'-OH for 3'-Cl; tests lipophilic/halogen fit at MET143_A/ILE190_A |
| **`CHEMBL14692`** | `CID 54681234` | `76.7%` | `O=c1cc(-c2ccc(O)cc2)oc(O)c1SCc1ccccc1` | 326.4 / 92.1 / 3.6 | ChEMBL/PubChem-indexed; Walks OH from meta (3') to para (4'); probes GLN148_A vs MET143_A vector |
| **`CHEMBL278499`** | `CID 54681396` | `72.9%` | `O=c1cc(-c2cccc(C(F)(F)F)c2)oc(O)c1SCc1ccccc1` | 378.4 / 71.8 / 4.9 | ChEMBL/PubChem-indexed; Swaps 3'-OH for 3'-CF3; tests bulky dipole in LEU191_A/MET143_A pocket |
| **`CHEMBL441952`** | `CID 54681381` | `68.6%` | `O=c1cc(-c2cccc(OC(F)(F)F)c2)oc(O)c1SCc1ccccc1` | 394.4 / 81.1 / 5.2 | ChEMBL/PubChem-indexed; Swaps 3'-OH for 3'-OCF3; probes extended fluoromethoxy space-filling |
| **Neg-Ctrl (Bis-O-Methylated 3'-OMe Pyrone)** | `Designed` | `SAR-Ctrl` | `COc1cccc(-c2cc(=O)c(SCc3ccccc3)c(OC)o2)c1` | — | Methylates both the pyrone hydroxyl and 3'-OH (HBD 2 -> 0), eliminating H-bond donors to GLN148_A, NAD302_A, and PRO183_A/GLY184_A while crowding ALA140_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the bis-OMe negative control is predicted to lose >20-fold IC50 vs parent CHEMBL15182, while 3'-H (CHEMBL14930) vs 3'-Cl (CHEMBL14759) vs 3'-CF3 (CHEMBL278499) vs 4'-OH (CHEMBL14692) tests whether 3'-OH donates an H-bond or fills MET143_A.
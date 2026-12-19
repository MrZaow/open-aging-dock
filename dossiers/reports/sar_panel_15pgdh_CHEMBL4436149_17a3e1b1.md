<!-- task_key=sar_panel:15pgdh_CHEMBL4436149 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL4436149`
- **Parent Lead**: `CHEMBL4436149` (`CID 155511673`, `MW 395.7`, `TPSA 94.2`, `XLogP 2.8`)
- **Docking & MD**: `-10.08 kcal/mol`, MD RMSD `1.962 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL4436149`)** | `CID 155511673` | `100.0%` | `NC(=O)c1c(F)ccc(OCc2nn(Cc3ccc(Cl)cc3)c(=O)o2)c1F` | 395.7 / 94.2 / 2.8 | Reference lead (`-10.08 kcal/mol`, `1.962 A`, `STABLE_BINDER`) |
| **`CHEMBL4446049`** | `CID 155518213` | `85.5%` | `NC(=O)c1c(F)ccc(OCc2nn(Cc3ccc(Br)cc3)c(=O)o2)c1F` | 440.2 / 94.2 / 2.9 | ChEMBL/PubChem-indexed; Swaps 4-Cl for 4-Br on benzyl; probes halogen-bond/volume at ILE190_A/ILE210_A |
| **`CHEMBL4453896`** | `CID 155523683` | `81.0%` | `CC(C)(C)c1ccc(Cn2nc(COc3ccc(F)c(C(N)=O)c3F)oc2=O)cc1` | 417.4 / 94.2 / 3.9 | ChEMBL/PubChem-indexed; Swaps 4-Cl for 4-tBu on benzyl; tests bulky lipophilic fill in LEU191_A/ILE194_A |
| **`CHEMBL4443096`** | `CID 155516373` | `73.7%` | `NC(=O)c1c(F)ccc(OCc2nn(-c3ccc(Cl)cc3)c(=O)o2)c1F` | 381.72 / 94.2 / 2.9 | ChEMBL/PubChem-indexed; Deletes benzylic CH2 (N-(4-ClPh)); rigidifies oxadiazolone-aryl dihedral |
| **`CHEMBL4471088`** | `CID 155534991` | `66.1%` | `NC(=O)c1c(F)ccc(OCc2nn(-c3ccc(Cl)cc3Cl)c(=O)o2)c1F` | 416.2 / 94.2 / 3.5 | ChEMBL/PubChem-indexed; N-(2,4-diClPh) direct aryl; adds ortho-Cl twist probing MET143_A/ALA140_A |
| **`CHEMBL4568643`** | `CID 155560753` | `64.5%` | `NC(=O)c1c(F)ccc(OCc2nn(-c3cccc(Cl)c3)c(=O)o2)c1F` | 381.72 / 94.2 / 2.9 | ChEMBL/PubChem-indexed; N-(3-ClPh) direct aryl; walks Cl from para to meta vector |
| **Neg-Ctrl (N,N-Dimethylbenzamide Analog)** | `Designed` | `SAR-Ctrl` | `CN(C)C(=O)c1c(F)ccc(OCc2nn(Cc3ccc(Cl)cc3)c(=O)o2)c1F` | — | Converts the primary 2,6-difluorobenzamide NH2 into a tertiary N,N-dimethylamide (HBD 1 -> 0), removing amide H-bond donation to GLN148_A/NAD302_A and clashing with ALA140_A/GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the N,N-dimethylamide negative control is predicted to lose >25-fold IC50 vs parent CHEMBL4436149, while flexible benzyl CHEMBL4446049 vs direct aryl CHEMBL4443096 tests a >=5-fold conformational cliff across ILE190_A/ILE210_A.
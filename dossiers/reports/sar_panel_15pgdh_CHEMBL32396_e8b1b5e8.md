<!-- task_key=sar_panel:15pgdh_CHEMBL32396 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL32396`
- **Parent Lead**: `CHEMBL32396` (`CID 13079674`, `MW 347.4`, `TPSA 58.6`, `XLogP 4.9`)
- **Docking & MD**: `-10.611 kcal/mol`, MD RMSD `2.342 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL32396`)** | `CID 13079674` | `100.0%` | `O=C(O)c1ccc(NCCc2ccc(OCc3ccccc3)cc2)cc1` | 347.4 / 58.6 / 4.9 | Reference lead (`-10.611 kcal/mol`, `2.342 A`, `STABLE_BINDER`) |
| **`CHEMBL32343`** | `CID 13079683` | `85.7%` | `O=C(O)c1ccc(NCCCc2ccc(OCc3ccccc3)cc2)cc1` | 361.4 / 58.6 / 5.2 | PubChem Vendors (J&H Chemical Co.,ltd, RR Scientific); Extends ethylene to propylene (+1 CH2); probes PHE185_A/ILE190_A subpocket depth |
| **`CHEMBL443252`** | `CID 13079672` | `76.2%` | `O=C(O)c1ccc(NCc2ccc(OCc3ccccc3)cc2)cc1` | 333.4 / 58.6 / 4.4 | PubChem Vendors (RR Scientific, J&H Chemical Co.,ltd); Contracts ethylene to methylene (-1 CH2); tests shortened rigidified linker |
| **`CHEMBL31843`** | `CID 13079675` | `74.5%` | `CCOC(=O)c1ccc(NCCc2ccc(OCc3ccccc3)cc2)cc1` | 375.5 / 47.6 / 5.5 | PubChem Vendors (J&H Chemical Co.,ltd, RR Scientific); Ethyl ester of parent acid; directly masks carboxylate anchor at SER138_A/GLN148_A |
| **`CHEMBL27614`** | `CID 13079655` | `73.7%` | `O=C(O)c1ccc(NCCc2ccccc2)cc1` | 241.28 / 49.3 / 3.4 | PubChem Vendors (J&H Chemical Co.,ltd, RR Scientific); Deletes distal benzyloxy (BnO) group; tests ILE190_A/ILE194_A hydrophobic tail |
| **`CHEMBL3134411`** | `CID 73880` | `68.4%` | `O=C(O)c1ccc(OCc2ccccc2)cc1` | 228.24 / 46.5 / 3.3 | PubChem Vendors (Enamine, TargetMol); 4-(Benzyloxy)benzoic acid core; minimal fragment deleting phenethyl-NH spacer |
| **Neg-Ctrl (N,N-Dimethylamide / N-Me Amine)** | `Designed` | `SAR-Ctrl` | `CN(C)C(=O)c1ccc(N(C)CCc2ccc(OCc3ccccc3)cc2)cc1` | — | Converts both the benzoic acid COOH to N,N-dimethylamide and the aniline NH to N-Me (HBD 2 -> 0), eliminating PGE2-mimetic carboxylate/NH anchoring to SER138_A, GLN148_A, and NAD302_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the N,N-dimethylamide/N-Me negative control (>25-fold loss) and ethyl ester CHEMBL31843 (>=10-fold loss) directly test carboxylate necessity at SER138_A/GLN148_A, while C1 (CHEMBL443252) -> C2 (parent) -> C3 (CHEMBL32343) maps the optimal span to ILE190_A.
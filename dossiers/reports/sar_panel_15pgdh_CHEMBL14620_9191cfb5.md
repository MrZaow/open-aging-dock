<!-- task_key=sar_panel:15pgdh_CHEMBL14620 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL14620`
- **Parent Lead**: `CHEMBL14620` (`CID 54681395`, `MW 326.4`, `TPSA 92.1`, `XLogP 3.6`)
- **Docking & MD**: `-9.835 kcal/mol`, MD RMSD `2.179 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 60% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL14620`)** | `CID 54681395` | `100.0%` | `O=c1cc(-c2ccccc2O)oc(O)c1SCc1ccccc1` | 326.4 / 92.1 / 3.6 | Reference lead (`-9.835 kcal/mol`, `2.179 A`, `STABLE_BINDER`) |
| **`CHEMBL14707`** | `CID 54681305` | `77.3%` | `O=c1cc(-c2ccccc2Cl)oc(O)c1SCc1ccccc1` | 344.8 / 71.8 / 4.6 | ChEMBL/PubChem-indexed; Swaps 2'-OH for 2'-Cl; replaces HBD with lipophilic ortho-Cl at GLN148_A/PHE185_A |
| **`CHEMBL14930`** | `CID 54689059` | `75.6%` | `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccccc1` | 310.4 / 71.8 / 4 | ChEMBL/PubChem-indexed; Deletes 2'-OH (unsubstituted Ph, PD 150280); isolates ortho-OH contribution |
| **`CHEMBL14692`** | `CID 54681234` | `70.5%` | `O=c1cc(-c2ccc(O)cc2)oc(O)c1SCc1ccccc1` | 326.4 / 92.1 / 3.6 | ChEMBL/PubChem-indexed; Walks OH from ortho (2') to para (4'); probes MET143_A/ILE194_A polar reach |
| **`CHEMBL15182`** | `CID 54681505` | `67.4%` | `O=c1cc(-c2cccc(O)c2)oc(O)c1SCc1ccccc1` | 326.4 / 92.1 / 3.6 | ChEMBL/PubChem-indexed; Walks OH from ortho (2') to meta (3'); probes ILE190_A/LEU139_A pocket edge |
| **`CHEMBL14759`** | `CID 54681222` | `64.6%` | `O=c1cc(-c2cccc(Cl)c2)oc(O)c1SCc1ccccc1` | 344.8 / 71.8 / 4.6 | ChEMBL/PubChem-indexed; Meta-Cl (3'-Cl) analog; tests lipophilic meta substitution near ILE210_A |
| **Neg-Ctrl (Bis-O-Methylated Pyrone)** | `Designed` | `SAR-Ctrl` | `COc1ccccc1-c1cc(=O)c(SCc2ccccc2)c(OC)o1` | — | Methylates both the pyrone hydroxyl and 2'-hydroxyphenyl OH (HBD 2 -> 0), eliminating polar anchoring to GLN148_A and NAD302_A while introducing steric clash at ALA140_A/GLY184_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the bis-OMe negative control is predicted to show >20-fold IC50 loss vs parent CHEMBL14620, while the OH-walk series (CHEMBL14620 2'-OH vs CHEMBL15182 3'-OH vs CHEMBL14692 4'-OH vs CHEMBL14930 H) distinguishes intramolecular vs direct MET143_A/GLN148_A H-bonding.
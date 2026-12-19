<!-- task_key=sar_panel:15pgdh_CHEMBL37232 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL37232`
- **Parent Lead**: `CHEMBL37232` (`CID 20537508`, `MW 337.34`, `TPSA 126`, `XLogP 1.1`)
- **Docking & MD**: `-10.544 kcal/mol`, MD RMSD `2.314 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A`
- **Catalog Source**: ChEMBL `/similarity/{parent}/70.json` + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL37232`)** | `CID 20537508` | `100.0%` | `CC(=O)Nc1ccc(-c2cc(C)cc(C(=O)Nc3nn[nH]n3)n2)cc1` | 337.34 / 126 / 1.1 | Reference lead (`-10.544 kcal/mol`, `2.314 A`, `STABLE_BINDER`) |
| **`CHEMBL22621`** | `CID 133334` | `82.0%` | `CNc1ccc(-c2cc(C)cc(C(=O)Nc3nn[nH]n3)n2)cc1` | 309.33 / 108 / 1.9 | PubChem Vendors (RR Scientific, Shenghe Chemical); Swaps 4-NHAc for 4-NHMe (Tmmppc); tests acetamide carbonyl loss at MET213_A/PRO144_A |
| **`CHEMBL37069`** | `CID 44284511` | `81.2%` | `Cc1ccc(-c2cc(C)cc(C(=O)Nc3nn[nH]n3)n2)cc1` | 294.31 / 96.5 / 2.3 | ChEMBL/PubChem-indexed; Swaps 4-NHAc for 4-Me (TPSA 125 -> 96.5); deletes polar tail completely |
| **`CHEMBL37499`** | `CID 12811095` | `76.5%` | `Cc1cc(C(=O)Nc2nn[nH]n2)nc(-c2ccc(N)cc2)c1` | 295.30 / 122 / 1.3 | ChEMBL/PubChem-indexed; Deacetylates 4-NHAc to 4-NH2; retains aniline HBD at distal pocket |
| **`CHEMBL35876`** | `CID 44284259` | `76.0%` | `Cc1cc(C(=O)Nc2nn[nH]n2)nc(-c2ccccc2)c1` | 280.28 / 96.5 / 1.9 | ChEMBL/PubChem-indexed; Unsubstituted phenyl; tests basal biaryl-picolinamide potency without 4-substituent |
| **`CHEMBL38035`** | `CID 12811074` | `75.9%` | `COc1cc(C(=O)Nc2nn[nH]n2)nc(-c2ccc(NC(C)=O)cc2)c1` | 353.34 / 135 / 0.7 | ChEMBL/PubChem-indexed; Swaps pyridine 4-Me for 4-OMe; probes polar tolerance near ILE190_A/LEU191_A |
| **Neg-Ctrl (Des-Tetrazole Phenylamide)** | `Designed` | `SAR-Ctrl` | `CC(=O)Nc1ccc(-c2cc(C)cc(C(=O)Nc3ccccc3)n2)cc1` | — | Replaces the acidic 1H-tetrazol-5-yl bioisostere with a neutral phenyl ring (TPSA 125 -> 71.1), abolishing anionic/H-bond anchoring to GLN148_A and NAD302_A near GLY184_A/PRO144_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, the des-tetrazole negative control is predicted to lose >30-fold IC50 vs parent CHEMBL37232, while CHEMBL37069 (4-Me) vs CHEMBL22621 (4-NHMe) vs CHEMBL37499 (4-NH2) quantifies the MET213_A/PRO144_A tail increment.
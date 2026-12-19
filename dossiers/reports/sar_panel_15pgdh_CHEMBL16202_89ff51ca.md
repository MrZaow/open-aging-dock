<!-- task_key=sar_panel:15pgdh_CHEMBL16202 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL16202`
- **Parent Lead**: `CHEMBL16202` (`CID 13615451`, `MW 236.26`, `TPSA 26.3`, `XLogP 4`)
- **Docking & MD**: `-10.185 kcal/mol`, MD RMSD `2.248 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- **Catalog Source**: ChEMBL `/similarity` (expanded from 70% to 50% threshold to yield >=5 close analogs) + PubChem PUG-REST (`/property/IsomericSMILES,MolecularWeight,TPSA,XLogP/JSON`).

| Analog / ID | PubChem CID | ChEMBL Tanimoto | SMILES | MW / TPSA / XLogP | Source & Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL16202`)** | `CID 13615451` | `100.0%` | `O=c1occcc1Cc1ccc2ccccc2c1` | 236.26 / 26.3 / 4 | Reference lead (`-10.185 kcal/mol`, `2.248 A`, `STABLE_BINDER`) |
| **`CHEMBL277772`** | `CID 13660351` | `64.7%` | `O=c1occcc1Cc1ccccc1` | 186.21 / 26.3 / 2.7 | PubChem Vendors (Ambinter); Truncates 2-naphthyl to phenyl (MW 236 -> 186); probes LEU139_A/PHE185_A pi-surface |
| **`CHEMBL16216`** | `CID 13615448` | `60.0%` | `O=c1oc(Br)ccc1Cc1ccc2ccccc2c1` | 315.16 / 26.3 / 4.9 | ChEMBL/PubChem-indexed; Adds C6-Br on pyrone ring; probes halogen-bond/electrophilicity near SER138_A |
| **`CHEMBL276105`** | `CID 13615446` | `60.0%` | `O=c1oc(Cl)ccc1Cc1ccc2ccccc2c1` | 270.71 / 26.3 / 4.8 | ChEMBL/PubChem-indexed; Adds C6-Cl on pyrone ring; matched halogen control vs C6-Br |
| **`CHEMBL275180`** | `CID 13615458` | `57.9%` | `O=c1occcc1Cc1cccc2ccccc12` | 236.26 / 26.3 / 4 | ChEMBL/PubChem-indexed; 1-Naphthyl regioisomer; tests ring-orientation vector at ILE190_A/LEU191_A |
| **`CHEMBL16016`** | `CID 13615447` | `52.4%` | `O=c1ccc(Cc2ccc3ccccc3c2)c(Cl)o1` | 270.71 / 26.3 / 4.3 | ChEMBL/PubChem-indexed; 6-Chloro-5-(2-naphthylmethyl) isomer; shifts pyrone attachment relative to C=O |
| **Neg-Ctrl (2-Benzylnaphthalene (Des-Lactone))** | `Designed` | `SAR-Ctrl` | `c1ccc2cc(Cc3ccccc3)ccc2c1` | — | Replaces the 2H-pyran-2-one lactone with an apolar phenyl ring (TPSA 26.3 -> 0), completely ablating lactone carbonyl H-bond acceptance at SER138_A, GLN148_A, and NAD302_A. |

### Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
In the 15-PGDH fluorometric NADH/PGE2 panel, des-lactone 2-benzylnaphthalene is predicted to lose >25-fold IC50 vs parent CHEMBL16202, and phenyl truncation CHEMBL277772 is predicted to drop >=4-fold, validating dual lactone (SER138_A) + naphthyl (PHE185_A/LEU139_A) engagement.
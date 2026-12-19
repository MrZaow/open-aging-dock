<!-- task_key=sar_panel:15pgdh_CHEMBL14792 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL14792` (`CHEMBL14792`, `CID 54681484`)
- **Parent Structure**: `Cc1cccc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)c1` (MW `324.4`, TPSA `71.8 A^2`, XLogP `4.4`, HBD `1`, HBA `4`)
- **Docking & MD Context**: `consensus = -10.075 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.318 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL15001` | `CID 54681225` (WMSBSVNHGFBMSQ-UHFFFAOYSA-N) | `86.7%` | `324.4` / `71.8` / `4.4` | `CC1=CC(=CC=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | Constitutional isomer: moves `m-Me` to `3-(3-methylbenzyl)thio` — Tests whether `m-Me` vector prefers 6-aryl (`ILE190_A`) or S-benzyl (`PHE185_A`) |
| `CHEMBL14751` | `CID 54681274` (WTBSHZPSBBMFFV-UHFFFAOYSA-N) | `82.2%` | `338.4` / `71.8` / `4.7` | `CC1=CC(=CC(=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O)C` | `6-(m-tolyl)` -> `6-(3,5-dimethylphenyl)` — Adds symmetric second meta-methyl to probe `ILE190_A` / `ILE194_A` / `LEU191_A` |
| `CHEMBL15246` | `CID 54690968` (PubChem indexed) | `78.7%` | `338.4` / `71.8` / `4.8` | `CCC1=CC(=CC=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` | `6-(m-tolyl)` -> `6-(3-ethylphenyl)` — Homologates `m-Me -> m-Et` to probe lipophilic depth |
| `CHEMBL14262` | `CID 54681367` (PTTRVYOYJOLXDP-UHFFFAOYSA-N) | `78.3%` | `324.4` / `71.8` / `4.4` | `CC1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `6-phenyl` + `3-(4-methylbenzyl)thio` — Walks methyl onto para position of the S-benzyl arm (`MET143_A` / `PHE185_A`) |
| `CHEMBL14931` | `CID 54681193` (HRQKATLKWZKTOX-UHFFFAOYSA-N) | `78.3%` | `324.4` / `71.8` / `4.4` | `CC1=CC=C(C=C1)C2=CC(=C(C(=O)O2)SCC3=CC=CC=C3)O` | `6-(p-tolyl)` regioisomer — Shifts methyl from meta to para on 6-aryl ring (`ALA140_A` / `LEU139_A` axis) |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **3-(benzylthio)-4-methoxy-6-(m-tolyl)-2H-pyran-2-one**
- **RDKit-Validated SMILES**: `COc1cc(-c2cccc(C)c2)oc(=O)c1SCc1ccccc1` (MW `338.43`, TPSA `39.4 A^2`, cLogP `4.92`, HBD `1 -> 0`)
- **Mechanistic Rationale**: 4-O-methylation caps the acidic enolic `4-OH` (`pKa ~4.5`, `HBD 1 -> 0`, `TPSA 71.8 -> 39.4 A^2`) of the `2H-pyran-2-one` core, eliminating the polar/anionic H-bond to `GLN148_A` and `NAD302_A` while keeping the `m-tolyl` and `benzylthio` hydrophobic groups intact.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, 4-O-methylation is predicted to produce a `>=25-fold` potency cliff (`IC50` loss upon `4-OH` capping). Furthermore, testing the matched constitutional isomer `CHEMBL15001` (`m-Me` shifted from `6-aryl` to `3-S-benzyl`) alongside `CHEMBL14751` (`3,5-diMe`) and `CHEMBL14931` (`p-tolyl`) discriminates whether `ILE190_A`/`ILE194_A` or `PHE185_A`/`MET143_A` drives hydrophobic potency.
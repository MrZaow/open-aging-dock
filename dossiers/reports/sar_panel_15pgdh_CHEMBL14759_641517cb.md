<!-- task_key=sar_panel:15pgdh_CHEMBL14759 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL14759` (`CHEMBL14759`, `CID 54681222`)
- **Parent Structure**: `O=c1cc(-c2cccc(Cl)c2)oc(O)c1SCc1ccccc1` (MW `344.8`, TPSA `71.8 A^2`, XLogP `4.6`, HBD `1`, HBA `4`)
- **Docking & MD Context**: `consensus = -9.982 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.08 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL14930` | `CID 54689059` (PD 150280) | `78.6%` | `310.4` / `71.8` / `4` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `PD 150280`; des-chloro `6-phenyl` parent — Quantifies contribution of the `3'-Cl` substituent in `ILE190_A` / `ILE194_A` / `LEU191_A` |
| `CHEMBL15182` | `CID 54681505` (FVEMWMDOZAQFGE-UHFFFAOYSA-N) | `77.8%` | `326.4` / `92.1` / `3.6` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)O)O` | `3'-Cl` -> `3'-OH` (m-hydroxyphenyl) — Swaps lipophilic `3'-Cl` for H-bond donor/acceptor targeting `GLN148_A` / `NAD302_A` |
| `CHEMBL278499` | `CID 54681396` (YBLPDUZVKFBVDZ-UHFFFAOYSA-N) | `70.0%` | `378.4` / `71.8` / `4.9` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC(=CC=C3)C(F)(F)F)O` | `3'-Cl` -> `3'-CF3` — Tests bulkier electron-withdrawing lipophile in the `ILE190_A` / `MET143_A` subpocket |
| `CHEMBL14692` | `CID 54681234` (ZIKPTONHXJJYJH-UHFFFAOYSA-N) | `69.6%` | `326.4` / `92.1` / `3.6` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=C(C=C3)O)O` | `3'-Cl` -> `4'-OH` (para-hydroxyphenyl) — Walks polar OH from meta to para vector (`LEU139_A` / `PHE185_A` exit) |
| `CHEMBL14707` | `CID 54681305` (PubChem indexed) | `68.8%` | `344.8` / `71.8` / `4.6` | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3Cl)O` | `3'-Cl` -> `2'-Cl` (ortho-chlorophenyl regioisomer) — Induces pyrone-aryl torsional twist to probe coplanarity requirement |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **3-(benzylthio)-6-(3-chlorophenyl)-4-methoxy-2H-pyran-2-one**
- **RDKit-Validated SMILES**: `COc1cc(-c2cccc(Cl)c2)oc(=O)c1SCc1ccccc1` (MW `358.85`, TPSA `39.4 A^2`, cLogP `5.26`, HBD `1 -> 0`)
- **Mechanistic Rationale**: 4-O-methylation converts the acidic enolic `4-OH` (`pKa ~4-5`, `HBD 1 -> 0`, `TPSA 71.8 -> 39.4 A^2`) of the pyran-2-one core into a neutral methyl enol ether, eliminating H-bond/ionic anchoring to `GLN148_A` and `NAD302_A` while preserving both the 3-chlorophenyl and benzylthio lipophilic arms.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, 4-O-methylation is predicted to produce a `>=25-fold` potency cliff by severing the `GLN148_A`/`NAD302_A` polar anchor. Across the 6-aryl matched series (`CHEMBL14759` `3'-Cl` vs `CHEMBL14930` `H`, `CHEMBL15182` `3'-OH`, `CHEMBL278499` `3'-CF3`, and `CHEMBL14707` `2'-Cl`), a `>=5-fold` drop in `CHEMBL14707` or gain in `CHEMBL278499` tests whether `ILE190_A`/`ILE194_A`/`LEU191_A` demands meta-lipophilic coplanarity.
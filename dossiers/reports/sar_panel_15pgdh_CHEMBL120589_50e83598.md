<!-- task_key=sar_panel:15pgdh_CHEMBL120589 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL120589` (`CHEMBL120589`, `CID 44346550`)
- **Parent Structure**: `Cc1cc(C)cc(COC[C@@H](N)Cc2ccc3ccccc3c2)c1` (MW `319.4`, TPSA `35.3 A^2`, XLogP `4.6`, HBD `1`, HBA `2`)
- **Docking & MD Context**: `consensus = -10.366 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.248 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL68670` | `CID 19003143` (PubChem indexed) | `100.0%` | `319.4` / `35.3` / `4.6` | `CC1=CC(=CC(=C1)COCC(CC2=CC3=CC=CC=C3C=C2)N)C` | Racemic counterpart of `(2S)` parent (`sim 100%`) — Directly tests chiral stereoselectivity at `SER138_A` / `GLN148_A` / `NAD302_A` |
| `CHEMBL305274` | `CID 19003169` (PubChem indexed) | `72.5%` | `269.4` / `35.3` / `3.4` | `CC1=CC(=CC(=C1)COCC(CC2=CC=CC=C2)N)C` | `2-naphthyl -> phenyl` truncation (racemic) — Quantifies fused naphthyl ring contribution in `PHE185_A` / `ILE190_A` / `ILE194_A` |
| `CHEMBL302719` | `CID 19003165` (PubChem indexed) | `65.2%` | `319.4` / `35.3` / `4.6` | `CC1=CC(=CC(=C1)COCC(CC2=CC=CC3=CC=CC=C32)N)C` | `2-naphthyl -> 1-naphthyl` regioisomer — Tests 1- vs 2-naphthyl steric packing against `LEU139_A` / `LEU191_A` |
| `CHEMBL71553` | `CID 44308931` (PubChem indexed) | `55.8%` | `255.35` / `35.3` / `2.9` | `CC1=CC(=CC(=C1)COC[C@@H](C2=CC=CC=C2)N)C` | `(2R)`-phenylglycinol ether (deletes `-CH2-` spacer to Ph) — Tightens aryl-amine spacing to map chiral pocket geometry |
| `CHEMBL332843` | `CID 44346476` (PubChem indexed) | `54.9%` | `308.4` / `51` / `3.7` | `CC1=CC(=CC(=C1)COC[C@H](CC2=CNC3=CC=CC=C32)N)C` | `(2S)` `2-naphthyl -> 3-indolyl` bioisostere — Inverts stereocenter and introduces indole NH donor (`TPSA 51.0 A^2`) |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **(S)-N-(1-((3,5-dimethylbenzyl)oxy)-3-(naphthalen-2-yl)propan-2-yl)acetamide**
- **RDKit-Validated SMILES**: `CC(=O)N[C@H](COCc1cc(C)cc(C)c1)Cc1ccc2ccccc2c1` (MW `361.49`, TPSA `38.3 A^2`, cLogP `4.72`, HBD `1 -> 1`)
- **Mechanistic Rationale**: N-acetylation converts the protonatable `(2S)` primary amine (`pKa ~9`, cationic at assay pH 7.4) into a neutral secondary acetamide (`TPSA 35.3 -> 38.3 A^2`), abolishing the electrostatic/H-bond anchor with `SER138_A` / `GLN148_A` / `NAD302_A` and adding steric bulk next to the chiral center.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, N-acetylation is predicted to cause a `>=20-fold` potency cliff by removing the cationic amine anchor. Comparing `(2S)` `CHEMBL120589` vs racemate `CHEMBL68670` quantifies chiral preference at `SER138_A`/`NAD302_A` (~2-fold vs >10-fold), while `CHEMBL305274` (`Ph`), `CHEMBL302719` (`1-naphthyl`), and `CHEMBL332843` (`3-indolyl`) dissect `PHE185_A`/`ILE190_A` aromatic packing.
<!-- task_key=sar_panel:15pgdh_CHEMBL120277 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL120277` (`CHEMBL120277`, `CID 11254426`)
- **Parent Structure**: `c1ccc2cc(-c3cc(C4CCNCC4)n[nH]3)ccc2c1` (MW `277.4`, TPSA `40.7 A^2`, XLogP `3.3`, HBD `2`, HBA `2`)
- **Docking & MD Context**: `consensus = -10.274 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.235 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL5572813` | `CID 66490949` (885654-40-0; EN300-1866366) | `71.8%` | `227.30` / `40.7` / `2` | `C1CNCCC1C2=CC(=NN2)C3=CC=CC=C3` | `CAS 885654-40-0`; `2-naphthyl -> phenyl` truncation — Measures hydrophobic energy of distal fused ring in `ILE190_A` / `LEU191_A` |
| `CHEMBL121885` | `CID 11301624` (PubChem indexed) | `68.2%` | `319.4` / `49.9` / `3.6` | `C1CNCCC1C2=CC(=NN2)C3=CC=C(C=C3)OC4=CC=CC=C4` | `2-naphthyl -> 4-phenoxyphenyl` — Replaces rigid fused naphthyl with flexible biaryl ether toward `MET143_A` |
| `CHEMBL5568941` | `CID 84195208` (PubChem indexed) | `65.1%` | `263.29` / `40.7` / `2.2` | `C1CNCCC1C2=CC(=NN2)C3=CC(=C(C=C3)F)F` | `2-naphthyl -> 3,4-difluorophenyl` — Electron-deficient difluorophenyl bioisostere matching lipophilic footprint |
| `CHEMBL1735216` | `CID 1482145` (103660-49-7; MLS000720773) | `62.2%` | `277.4` / `40.7` / `3.3` | `C1CNCCC1C2=CC(=NN2)C3=CC=CC4=CC=CC=C43` | `CAS 103660-49-7`; `2-naphthyl -> 1-naphthyl` regioisomer — Tests aromatic vector twist (`LEU139_A` vs `ILE194_A`) at identical MW/TPSA |
| `CHEMBL5571348` | `CID 177657059` (PubChem indexed) | `61.4%` | `252.31` / `64.5` / `1.7` | `C1CNCCC1C2=CC(=NN2)C3=CC=C(C=C3)C#N` | `2-naphthyl -> 4-cyanophenyl` — Introduces polar `-CN` H-bond acceptor (`TPSA 64.5 A^2`) testing pocket polarity |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **1-(4-(1-methyl-5-(naphthalen-2-yl)-1H-pyrazol-3-yl)piperidin-1-yl)ethan-1-one**
- **RDKit-Validated SMILES**: `CC(=O)N1CCC(c2cc(-c3ccc4ccccc4c3)n(C)n2)CC1` (MW `333.44`, TPSA `38.1 A^2`, cLogP `3.97`, HBD `2 -> 0`)
- **Mechanistic Rationale**: Dual capping via piperidine N-acetylation and pyrazole N1-methylation (`HBD 2 -> 0`, `TPSA 40.7 -> 38.1 A^2`) simultaneously neutralizes the basic piperidine amine (eliminating ionic/H-bond interactions with `ASN95_A` / `NAD302_A`) and deletes the pyrazole NH donor (`GLN148_A` / `GLY184_A`).

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, the N-Ac/N1-Me double-capped negative control is predicted to show a `>=25-fold` potency cliff. Comparing `CHEMBL120277` (`2-naphthyl`) vs `CHEMBL1735216` (`1-naphthyl`), `CHEMBL5572813` (`Ph`), and `CHEMBL5571348` (`4-CN-Ph`) tests whether the `ASN95_A`/`NAD302_A`-anchored pyrazolyl-piperidine requires an extended `2-naphthyl` hydrophobic vector across `ILE190_A`/`LEU191_A`.
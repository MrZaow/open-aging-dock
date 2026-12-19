<!-- task_key=sar_panel:15pgdh_CHEMBL103112 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL103112` (`CHEMBL103112`, `CID 6539604`)
- **Parent Structure**: `O=C(Nc1[nH]nc2cc(-c3ccc(F)c(F)c3)ccc12)C1CC1` (PubChem Isomeric/Canonical SMILES `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=CC(=C(C=C4)F)F`; MW `313.30`, TPSA `57.8 A^2`, XLogP `3.3`, HBD `2`, HBA `4`)
- **Docking & MD Context**: `consensus = -10.072 kcal/mol`, `md_verdict = null`, `md_rmsd_mean_A = null`
- **Reported `15pgdh` Pocket Residues**: `ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, PHE185_A, PRO183_A, SER138_A, TYR151_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL280221` | `CID 6539602` (548797-22-4; SB-733371; PubChem vendors) | `75.5%` | `295.31` / `57.8` / `3.2` | `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=CC=CC=C4F` | `3,4-diF` -> `2-F` phenyl — Deletes para/meta fluorines and introduces ortho-twist in `ILE190_A` / `LEU139_A` / `PHE185_A` |
| `CHEMBL105213` | `CID 6539605` (SB-733894; Z4912279976; PubChem vendors) | `72.5%` | `313.30` / `57.8` / `3.3` | `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=C(C(=CC=C4)F)F` | `3,4-diF` -> `2,3-diF` regioisomer — Preserves MW/TPSA/XLogP while shifting ortho/meta dipole near `MET143_A` / `ILE190_A` |
| `CHEMBL106060` | `CID 6539601` (BDBM8377; PubChem/ChEMBL indexed) | `68.0%` | `294.31` / `86.9` / `1` | `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=CNC(=O)C=C4` | `3,4-diF-Ph` -> `6-oxo-1,6-dihydropyridin-3-yl` — Drops `XLogP` (`3.3 -> 1.0`, `TPSA 86.9`) to probe polar H-bonding near `ASN95_A` / `GLN148_A` |
| `CHEMBL261440` | `CID 6539603` (SB-735465; NSC756473; PubChem vendors) | `50.0%` | `313.30` / `57.8` / `3.3` | `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=C(C=CC(=C4)F)F` | `3,4-diF` -> `2,5-diF` regioisomer — Tests 2,5-diaryl plane twist and `PRO183_A` / `PHE185_A` hydrophobic fit |
| `CHEMBL419903` | `CID 6539607` (SB-735467; NSC756474; PubChem vendors) | `50.0%` | `295.31` / `57.8` / `3.2` | `C1CC1C(=O)NC2=NNC3=C2C=CC(=C3)C4=CC=C(C=C4)F` | `3,4-diF` -> `4-F` phenyl — Isolates para-fluoro contribution by removing the `3-F` substituent (`MET143_A` / `ILE190_A`) |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **N-(6-(3,4-difluorophenyl)-1-methyl-1H-indazol-3-yl)-N-methylcyclopropanecarboxamide**
- **ChEMBL-RDKit Validated SMILES**: `CN(C(=O)C1CC1)c1nn(C)c2cc(-c3ccc(F)c(F)c3)ccc12` (MW `341.36`, TPSA `38.1 A^2`, MolLogP `3.89`, HBD `2 -> 0`, QED `0.725`)
- **Mechanistic Rationale**: Dual N-methylation of the indazole `N1-H` and exocyclic cyclopropanecarboxamide `NH` (`HBD 2 -> 0`, `TPSA 57.8 -> 38.1 A^2`) ablates the bidentate donor/acceptor recognition motif anchoring catalytic/polar residues `SER138_A`, `TYR151_A`, `GLN148_A`, and `GLY184_A` while introducing steric clash at the polar subpocket face and leaving the `6-(3,4-difluorophenyl)` and cyclopropyl moieties intact.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In a `15-PGDH` fluorometric NADH/PGE2 enzyme panel (recombinant human 15-PGDH, `NAD+` + `PGE2`, `Ex 340 nm / Em 460 nm`, benchmarked against `SW033291`), the `N1,N`-dimethylated negative control is predicted to produce a `>=25-fold` potency cliff by disrupting the `SER138_A`/`TYR151_A`/`GLN148_A` H-bond network. Parallel profiling of parent `3,4-diF` (`CHEMBL103112`) vs `2,3-diF` (`CHEMBL105213`), `2,5-diF` (`CHEMBL261440`), `2-F` (`CHEMBL280221`), `4-F` (`CHEMBL419903`), and polar pyridone `CHEMBL106060` (`XLogP 1.0`) resolves whether coplanar meta/para-fluoro packing (`ILE190_A`/`MET143_A`) or polar H-bonding (`ASN95_A`) governs IC50.
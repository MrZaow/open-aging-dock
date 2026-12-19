<!-- task_key=sar_panel:15pgdh_CHEMBL4301136 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL4301136` (`CHEMBL4301136`, `CID 134816931`)
- **Parent Structure**: `NC1=NC2(CCCCC2)N(c2ccc(OCc3cn(Cc4ccccc4)nn3)cc2)C(N)=N1` (PubChem Isomeric/Canonical SMILES `C1CCC2(CC1)N=C(N=C(N2C3=CC=C(C=C3)OCC4=CN(N=N4)CC5=CC=CC=C5)N)N`; MW `444.5`, TPSA `120 A^2`, XLogP `2.2`, HBD `2`, HBA `4`)
- **Docking & MD Context**: `consensus = -10.038 kcal/mol`, `md_verdict = null`, `md_rmsd_mean_A = null`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL4300178` | `CID 134816933` (PubChem/ChEMBL indexed) | `83.9%` | `458.6` / `120` / `2.5` | `C1CCC2(CC1)N=C(N=C(N2C3=CC=C(C=C3)OCC4=CN(N=N4)CCC5=CC=CC=C5)N)N` | `N-benzyl` -> `N-phenethyl` (`+1 CH2` linker) — Maps distal phenyl reach into the `ILE190_A` / `LEU191_A` / `MET143_A` subpocket |
| `CHEMBL4302544` | `CID 134816971` (BDBM50290173; PubChem/ChEMBL indexed) | `81.2%` | `472.6` / `120` / `2.9` | `C1CCC2(CC1)N=C(N=C(N2C3=CC=C(C=C3)OCC4=CN(N=N4)CCCC5=CC=CC=C5)N)N` | `N-benzyl` -> `N-(3-phenylpropyl)` (`+2 CH2` linker) — Probes upper hydrophobic tunnel ceiling toward `LEU191_A` / `PRO183_A` |
| `CHEMBL4301722` | `CID 134816777` (PubChem/ChEMBL indexed) | `74.6%` | `472.5` / `137` / `2.2` | `C1CCC2(CC1)N=C(N=C(N2C3=CC=C(C=C3)OCC4=CN(N=N4)CC(=O)C5=CC=CC=C5)N)N` | `N-benzyl` -> `N-phenacyl` (`-CH2-C(=O)-Ph`, `TPSA 120 -> 137`) — Tests carbonyl H-bond acceptance (`GLN148_A`) & linker dipole |
| `CHEMBL4300278` | `CID 134816801` (PubChem/ChEMBL indexed) | `64.5%` | `352.4` / `111` / `0.7` | `C1CCC2(CC1)N=C(N=C(N2CC3=CN(N=N3)CC4=CC=CC=C4)N)N` | Truncates `-C6H4-O-CH2-` phenoxymethyl spacer -> `-CH2-` (`MW 352.4`, `XLogP 0.7`) — Measures contribution of central phenoxy ring at `ALA140_A` / `LEU139_A` |
| `CHEMBL4302637` | `CID 134816752` (PubChem/ChEMBL indexed) | `61.0%` | `542.6` / `155` / `2.2` | `C1CCC2(CC1)N=C(N=C(N2C3=CC=C(C=C3)OCC4=CN(N=N4)CCOC5=CC6=C(C=C5)C=CC(=O)O6)N)N` | `N-benzyl` -> `N-(2-(2-oxo-2H-chromen-7-yloxy)ethyl)` (`TPSA 155`) — Probes distal lactone polarity and extended bicyclic stacking at `PHE185_A` |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **11-(4-((1-benzyl-1H-1,2,3-triazol-4-yl)methoxy)phenyl)-N8,N8,N10,N10-tetramethyl-7,9,11-triazaspiro[5.5]undeca-7,9-diene-8,10-diamine**
- **ChEMBL-RDKit Validated SMILES**: `CN(C)C1=NC2(CCCCC2)N(c2ccc(OCc3cn(Cc4ccccc4)nn3)cc2)C(N(C)C)=N1` (MW `500.65`, TPSA `74.4 A^2`, MolLogP `4.22`, HBD `2 -> 0`, QED `0.505`)
- **Mechanistic Rationale**: Exhaustive `N,N,N',N'`-tetramethylation of both exocyclic `-NH2` groups on the spiro-dihydrotriazine warhead (`HBD 2 -> 0`, `TPSA 119.9 -> 74.4 A^2`) eliminates both primary amine H-bond donors targeting `GLN148_A`, `GLY184_A`, and `NAD302_A` while adding steric bulk around the amidine face and leaving the phenoxymethyl-triazole-benzyl tail unchanged.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel (recombinant human 15-PGDH, `NAD+` + `PGE2`, `Ex 340 nm / Em 460 nm`, benchmarked against `SW033291`), both `N,N,N',N'`-tetramethylation and central phenoxy truncation (`CHEMBL4300278`, `XLogP 0.7`) are predicted to trigger `>=20-fold` potency cliffs by disrupting the `GLN148_A`/`GLY184_A`/`NAD302_A` headgroup anchor or collapsing the `ALA140_A`/`LEU139_A` hydrophobic span. Comparing `CHEMBL4301136` (`C1` benzyl) vs `CHEMBL4300178` (`C2` phenethyl), `CHEMBL4302544` (`C3` phenylpropyl), `CHEMBL4301722` (phenacyl), and `CHEMBL4302637` (coumarin) maps optimal tail length along `ILE190_A`/`LEU191_A`.
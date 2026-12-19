<!-- task_key=sar_panel:15pgdh_CHEMBL112269 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL112269` (`CHEMBL112269`, `CID 14977508`)
- **Parent Structure**: `O=C(NCC1(c2ccccc2)CCCC1)Nc1ccc(F)cc1F` (PubChem Isomeric/Canonical SMILES `C1CCC(C1)(CNC(=O)NC2=C(C=C(C=C2)F)F)C3=CC=CC=C3`; MW `330.4`, TPSA `41.1 A^2`, XLogP `4.5`, HBD `2`, HBA `3`)
- **Docking & MD Context**: `consensus = -10.034 kcal/mol`, `md_verdict = null`, `md_rmsd_mean_A = null`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL418840` | `CID 14977509` (BDBM50042130; PubChem/ChEMBL indexed) | `73.9%` | `348.4` / `41.1` / `4.6` | `C1CCC(C1)(CNC(=O)NC2=C(C=C(C=C2F)F)F)C3=CC=CC=C3` | `2,4-diF` -> `2,4,6-triF` phenyl (cyclopentyl conserved) — Adds second ortho-F to enforce aryl-urea twist near `ALA140_A` / `LEU139_A` |
| `CHEMBL113372` | `CID 14977502` (SCHEMBL9818726; BDBM50042135; PubChem/ChEMBL indexed) | `62.7%` | `336.5` / `41.1` / `5.5` | `CC1=CC(=C(C=C1)NC(=O)NCC2(CCCCC2)C3=CC=CC=C3)C` | `2,4-diF` -> `2,4-diMe` + cyclopentyl -> cyclohexyl (`XLogP 5.5`) — Swaps fluorines for methyls & expands cycloalkyl packing at `ILE190_A` / `ILE210_A` |
| `CHEMBL326657` | `CID 14977492` (BDBM50042073; PubChem/ChEMBL indexed) | `62.0%` | `376.4` / `41.1` / `5.7` | `C1CCC(CC1)(CNC(=O)NC2=CC=CC=C2C(F)(F)F)C3=CC=CC=C3` | `2,4-diF` -> `2-CF3` + cyclohexyl (`MW 376.4`, `XLogP 5.7`) — Probes bulky ortho-CF3 steric ceiling in `LEU191_A` / `MET143_A` / `MET213_A` |
| `CHEMBL323811` | `CID 14977490` (SCHEMBL9818610; BDBM50042102; PubChem/ChEMBL indexed) | `61.2%` | `322.4` / `41.1` / `5.2` | `CC1=CC=CC=C1NC(=O)NCC2(CCCCC2)C3=CC=CC=C3` | `2,4-diF` -> `2-Me` (o-tolyl) + cyclohexyl (`XLogP 5.2`) — Isolates mono-ortho-methyl fit vs `2,4-diMe` (`CHEMBL113372`) |
| `CHEMBL112032` | `CID 14977488` (SCHEMBL9818668; BDBM50042100; PubChem/ChEMBL indexed) | `60.9%` | `308.4` / `41.1` / `4.8` | `C1CCC(CC1)(CNC(=O)NC2=CC=CC=C2)C3=CC=CC=C3` | `2,4-diF` -> unsubstituted phenyl + cyclohexyl (`MW 308.4`) — Baseline des-fluoro control quantifying aryl substituent contribution |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **1-(2,4-difluorophenyl)-1,3-dimethyl-3-((1-phenylcyclopentyl)methyl)urea**
- **ChEMBL-RDKit Validated SMILES**: `CN(CC1(c2ccccc2)CCCC1)C(=O)N(C)c1ccc(F)cc1F` (MW `358.43`, TPSA `23.6 A^2`, MolLogP `4.96`, HBD `2 -> 0`, QED `0.757`)
- **Mechanistic Rationale**: `N,N'`-dimethylation of both central urea NH donors (`HBD 2 -> 0`, `TPSA 41.1 -> 23.6 A^2`) destroys the bidentate urea H-bond clamp engaging `GLN148_A`, `GLY184_A`, and `NAD302_A` while enforcing a non-planar cis-urea twist and retaining both the `1-phenylcyclopentylmethyl` and `2,4-difluorophenyl` hydrophobic arms.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel (recombinant human 15-PGDH, `NAD+` + `PGE2`, `Ex 340 nm / Em 460 nm`, benchmarked against `SW033291`), `N,N'`-dimethylation of the urea linker is predicted to trigger a `>=25-fold` potency cliff by breaking the `GLN148_A`/`GLY184_A`/`NAD302_A` bidentate clamp. Profiling `CHEMBL112269` (`2,4-diF` cyclopentyl) alongside `CHEMBL418840` (`2,4,6-triF` cyclopentyl) and the cyclohexyl matched series (`CHEMBL113372` `2,4-diMe`, `CHEMBL326657` `2-CF3`, `CHEMBL323811` `2-Me`, `CHEMBL112032` `H`) tests whether `ALA140_A`/`ILE190_A`/`ILE210_A` prefers electron-poor fluorines over lipophilic methyls.
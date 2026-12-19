<!-- task_key=sar_panel:15pgdh_CHEMBL115768 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL115768` (`CHEMBL115768`, `CID 44341831`)
- **Parent Structure**: `Cc1ccc(NC(=O)CC2CCCCC2)cc1NC(=O)c1ccc(O)cc1` (MW `366.5`, TPSA `78.4 A^2`, XLogP `4.6`, HBD `3`, HBA `3`)
- **Docking & MD Context**: `consensus = -10.352 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.086 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL419763` | `CID 9929785` (PubChem indexed) | `80.4%` | `380.5` / `78.4` / `5` | `CC1=C(C=C(C=C1)NC(=O)CCC2CCCCC2)NC(=O)C3=CC=C(C=C3)O` | `CH2-Cy` -> `(CH2)2-Cy` (1-carbon linker homologation) — Maps chain-length reach into the `ILE190_A` / `ILE194_A` / `LEU191_A` hydrophobic channel |
| `CHEMBL325078` | `CID 10570934` (PubChem indexed) | `78.4%` | `366.5` / `78.4` / `4.4` | `CC1=C(C=C(C=C1)NC(=O)CCC2CCCC2)NC(=O)C3=CC=C(C=C3)O` | `CH2-Cy` -> `(CH2)2-cyclopentyl` — Ring contraction + homologation testing lipophilic volume tolerance |
| `CHEMBL115205` | `CID 10500851` (PubChem indexed) | `77.4%` | `394.5` / `78.4` / `5.5` | `CC1=C(C=C(C=C1)NC(=O)CCCC2CCCCC2)NC(=O)C3=CC=C(C=C3)O` | `CH2-Cy` -> `(CH2)3-Cy` (2-carbon linker extension) — Tests upper steric ceiling near `MET143_A` / `MET213_A` |
| `CHEMBL114248` | `CID 10643563` (PubChem indexed) | `73.6%` | `381.5` / `90.5` / `4.1` | `CC1=C(C=C(C=C1)NC(=O)NCC2CCCCC2)NC(=O)C3=CC=C(C=C3)O` | Amide `-NHC(=O)CH2Cy` -> urea `-NHC(=O)NHCH2Cy` — Introduces extra H-bond donor (`TPSA 78.4->90.5 A^2`) near `GLN148_A` / `NAD302_A` |
| `CHEMBL324005` | `CID 10714923` (PubChem indexed) | `72.2%` | `382.5` / `87.7` / `4.7` | `CC1=C(C=C(C=C1)NC(=O)OCC2CCCCC2)NC(=O)C3=CC=C(C=C3)O` | Amide `-NHC(=O)CH2Cy` -> carbamate `-NHC(=O)OCH2Cy` — Swaps methylene for ether oxygen (`TPSA 87.7 A^2`) to probe linker polarity |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **N,N'-dimethylated bis-tertiary-amide analog (N-(5-(2-cyclohexyl-N-methylacetamido)-2-methylphenyl)-4-hydroxy-N-methylbenzamide)**
- **RDKit-Validated SMILES**: `Cc1ccc(N(C)C(=O)CC2CCCCC2)cc1N(C)C(=O)c1ccc(O)cc1` (MW `394.52`, TPSA `60.9 A^2`, cLogP `4.91`, HBD `3 -> 1`)
- **Mechanistic Rationale**: N,N'-dimethylation of both secondary anilide NH donors (`HBD 3 -> 1`, `TPSA 78.4 -> 60.9 A^2`) deletes both central amide H-bond donors targeting `GLN148_A` / `NAD302_A` / `GLY184_A` and enforces a cis-amide conformational twist that disrupts coplanar scaffold fit along `ALA140_A` / `LEU139_A`.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, N,N'-dimethylation is predicted to cause a `>=20-fold` potency cliff even with the 4-phenol intact. Meanwhile, comparing `CHEMBL115768` (`-CH2-Cy`) against homologs `CHEMBL419763` (`-C2H4-Cy`), `CHEMBL115205` (`-C3H6-Cy`), and polar linkers `CHEMBL114248` (urea) / `CHEMBL324005` (carbamate) defines the exact hydrophobic reach across `ILE190_A`/`ILE194_A`/`MET213_A`.
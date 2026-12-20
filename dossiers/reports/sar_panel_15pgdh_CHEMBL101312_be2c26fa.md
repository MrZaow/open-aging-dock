<!-- task_key=sar_panel:15pgdh_CHEMBL101312 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL101312`
**Docking & MD**: `consensus = -9.755 kcal/mol`, `md_verdict = STABLE_BINDER` (`RMSD = 2.568 A`).
**15-PGDH Pocket Residues**: `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`.
**Parent (`CHEMBL101312`)**: `CID 771426` | SMILES `O=C(CCN1CCN(Cc2ccccc2)CC1)Nc1ccccc1F` | `MW 341.4` | `TPSA 35.6` | `XLogP 2.5`.
**Retrieval Basis**: ChEMBL `/similarity/{parent}/70.json?limit=25` + PubChem PUG-REST (all 5 confirmed `Chemical Vendors=True` in PubChem).

### 1. Matched Close Analogs (ChEMBL + PubChem PUG-REST)
| ChEMBL ID | PubChem CID | Tanimoto | MW / TPSA / XLogP | Canonical / Isomeric SMILES | Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL101387` | `CID 1342605` | `75.0%` | `357.9` / `35.6` / `3` | `O=C(CCN1CCN(Cc2ccccc2)CC1)Nc1ccccc1Cl` | `2-F -> 2-Cl` anilide (PubChem vendors=True); ortho halogen size/lipophilicity probe (`XLogP 2.5 -> 3.0`) in `LEU139_A`/`ILE190_A` |
| `CHEMBL1390976` | `CID 3237425` | `74.4%` | `402.4` / `64.7` / `2` | `O=C(CCN1CCN(CC(=O)Nc2ccccc2F)CC1)Nc1ccccc1F` | Bis-(2-fluoroanilide) piperazine (PubChem vendors=True); replaces benzyl with second anilide (`TPSA 64.7`) probing `ASN95_A`/`GLN147_A` |
| `CHEMBL1387912` | `CID 771436` | `73.3%` | `327.4` / `35.6` / `2.8` | `O=C(CCN1CCN(c2ccccc2)CC1)Nc1ccccc1F` | N-phenylpiperazine truncation (PubChem vendors=True); deletes benzylic `-CH2-` linker, shortening span and lowering N4 basicity |
| `CHEMBL1310661` | `CID 772613` | `73.3%` | `337.5` / `35.6` / `2.7` | `Cc1ccccc1NC(=O)CCN1CCN(Cc2ccccc2)CC1` | `2-F -> 2-Me` anilide (PubChem vendors=True); steric match removing `C-F` dipole and ortho-F electron withdrawal |
| `CHEMBL101133` | `CID 14762592` | `70.8%` | `340.4` / `32.3` / `3.9` | `O=C(CCN1CCC(Cc2ccccc2)CC1)Nc1ccccc1F` | 4-benzylpiperidine swap (PubChem vendors=True); replaces distal piperazine N4 with CH (`TPSA 32.3`, `XLogP 3.9`) |

### 2. Matched Negative-Control Analog Hypothesis
- **N-methyl-2-fluoroanilide tertiary amide (`N-Me` anilide)**: `CN(C(=O)CCN1CCN(Cc2ccccc2)CC1)c1ccccc1F`
- **Mechanistic Basis**: N-methylates the secondary 2-fluoroanilide NH (`HBD: 1 -> 0`), abolishing amide H-bond donation to `GLN148_A` / `GLN147_A` / `ASN95_A` and forcing an orthogonal amide-aryl twist.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
- As `CHEMBL101312` has literature histamine H1R antagonism (`IC50 = 1.32 uM` in ChEMBL), evaluating these 5 commercial analogs in the **15-PGDH fluorometric NADH/PGE2 enzyme panel** (Ex/Em 340/460 nm) alongside an H1R counter-screen identifies the pharmacophore split: if `CHEMBL101133` (4-benzylpiperidine, lacking distal basic `N4`) preserves `15-PGDH` potency while losing H1R binding, only the proximal tertiary amine/anilide drives `15-PGDH` affinity. A `>=10-fold` drop for `CHEMBL1387912` (phenylpiperazine) or the `N-Me` anilide negative control confirms reliance on the extended benzyl pocket (`ILE190_A`/`ILE194_A`/`ILE210_A`) and anilide NH (`GLN148_A`/`GLN147_A`/`ASN95_A`).
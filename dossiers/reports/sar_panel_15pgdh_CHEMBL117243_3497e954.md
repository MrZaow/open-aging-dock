<!-- task_key=sar_panel:15pgdh_CHEMBL117243 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL117243`
**Docking & MD**: `consensus = -10.361 kcal/mol`, `md_verdict = STABLE_BINDER` (`RMSD = 2.791 A`).
**15-PGDH Pocket Residues**: `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, MET213_A`.
**Parent (`CHEMBL117243`)**: `CID 44343903` | SMILES `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccc2)c1` | `MW 338.4` | `TPSA 67.9` | `XLogP 3.9`.
**Retrieval Basis**: ChEMBL `/similarity/{parent}/70.json?limit=25` + PubChem PUG-REST (including InChIKey resolution for `CHEMBL424253`).

### 1. Matched Close Analogs (ChEMBL + PubChem PUG-REST)
| ChEMBL ID | PubChem CID | Tanimoto | MW / TPSA / XLogP | Canonical / Isomeric SMILES | Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL424253` | `CID 44343530` | `83.6%` | `352.4` / `67.9` / `4.3` | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2cccc(C)c2)c1` | 3'-methylbenzyloxy analog; tests tight hydrophobic fit in `ILE190_A`/`ILE194_A`/`MET213_A` (`XLogP 3.9 -> 4.3`) |
| `CHEMBL117511` | `CID 44343575` | `76.3%` | `414.5` / `67.9` / `5.6` | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccc2-c2ccccc2)c1` | Biphenyl-2-ylmethoxy expansion; probes steric ceiling of `ILE210_A`/`LEU139_A` (`MW 414.5`, `XLogP 5.6`) |
| `CHEMBL7251` | `CID 10648183` | `76.3%` | `474.4` / `67.9` / `5.7` | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2cc(C(F)(F)F)cc(C(F)(F)F)c2)c1` | 3',5'-bis(trifluoromethyl)benzyloxy extreme; strong lipophilic/electron-poor probe (`MW 474.4`, `XLogP 5.7`) |
| `CHEMBL6845` | `CID 10521037` | `75.9%` | `339.3` / `80.8` / `2.9` | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1` | Pyridin-2-ylmethoxy aza-scan; lowers `XLogP` (`3.9 -> 2.9`) and raises `TPSA` (`67.9 -> 80.8`) near `GLN147_A`/`GLN148_A` |
| `CHEMBL7083` | `CID 10835163` | `70.3%` | `406.4` / `107` / `3.8` | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2noc(-c3ccccc3)n2)c1` | 5-phenyl-1,2,4-oxadiazol-3-ylmethoxy linker extension; tests polar heterocycle tolerance (`TPSA 107.0 A^2`) |

### 2. Matched Negative-Control Analog Hypothesis
- **N4-methyl-1,2,4-oxadiazolidine-3,5-dione (`N-Me` dione cap)**: `C/C(=C\Cn1oc(=O)n(C)c1=O)c1cccc(OCc2ccccc2)c1`
- **Mechanistic Basis**: N-methylates the acidic `[1,2,4]oxadiazolidine-3,5-dione` imide NH (`HBD: 1 -> 0`), neutralizing the anionic/acidic PGE2-carboxylate mimic required to engage `GLN148_A`, `GLN147_A`, and `GLY184_A`.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
- In the **15-PGDH fluorometric NADH/PGE2 enzyme panel** (Ex/Em 340/460 nm), the acidic `1,2,4-oxadiazolidine-3,5-dione` headgroup acts as a `PGE2` carboxylate bioisostere (`TPSA 67.9 A^2`). Capping the imide NH in the `N4-Me` dione negative control is predicted to induce a `>20-fold` potency cliff by abolishing `GLN147_A`/`GLN148_A`/`GLY184_A` anchoring. Comparing polar `CHEMBL6845` (2-pyridyl, `XLogP 2.9`) and `CHEMBL7083` (oxadiazole, `TPSA 107.0`) against lipophilic `CHEMBL117511` (biphenyl) and `CHEMBL7251` (bis-CF3) maps the hydrophobic boundary across `ALA140_A`, `LEU139_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `MET143_A`, and `MET213_A`.
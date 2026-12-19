<!-- task_key=sar_panel:cd38_CHEMBL38599 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL38599` (`cd38`)
**Reported Pocket Contacts**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, TRP125_A, TRP189_A, VAL185_A` (`consensus = -10.615 kcal/mol`, `STABLE_BINDER`, MD RMSD `0.931 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL38599` | `44287575` | `100.0%` | `354.4` | `3.7` | `47.2` | `CC1(C2=C(C3=C(O1)C=CC(=C3)C#N)N4C=CC=C4C(O2)C5=CC=CC=C5)C` | Parent hit (`consensus = -10.615 kcal/mol`, MD `0.931 A`). |
| Analog | `CHEMBL288006` | `44287515` | `74.5%` | `292.3` | `2.4` | `47.2` | `CC1C2=CC=CN2C3=C(O1)C(OC4=C3C=C(C=C4)C#N)(C)C` | 12-phenyl -> 12-methyl tetracycle; tests `TRP125_A`/`TRP189_A` pi-stacking contribution (`74.5%` sim). |
| Analog | `CHEMBL325775` | `14517985` | `51.6%` | `292.3` | `2.2` | `53.3` | `CC1=C(C2=C(C=CC(=C2)C#N)OC1(C)C)N3C=CC=CC3=O` | Ring-opened 2-pyridone chromene-carbonitrile; introduces lactam `C=O` HBA near `SER186_A`/`LYS129_A`. |
| Analog | `CHEMBL356060` | `14511160` | `49.2%` | `308.3` | `2` | `62.6` | `CC1(C(=C(C2=C(O1)C=CC(=C2)C#N)N3C=CC=CC3=O)OC)C` | 3-methoxy-2-pyridone analog; adds C3-OMe HBA probing `ASP155_A`/`SER186_A` (`TPSA 62.6`). |
| Analog | `CHEMBL290133` | `44287856` | `42.4%` | `278.3` | `3.5` | `38` | `CCC1=CC=CN1C2=CC(OC3=C2C=C(C=C3)C#N)(C)C` | Ring-opened 2-ethylpyrrole chromene-carbonitrile; deletes oxazine O and pendant phenyl. |
| Analog | `CHEMBL290134` | `44287858` | `40.3%` | `250.29` | `2.7` | `38` | `CC1(C=C(C2=C(O1)C=CC(=C2)C#N)N3C=CC=C3)C` | Minimal 4-(pyrrol-1-yl)chromene-6-carbonitrile; fragment core deleting C2-ethyl and oxazine. |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`Des-nitrile 6-methyl chroman-oxazine-pyrrole` (`4,9,9-trimethyl-12-phenyl-8,11-dioxa-17-azatetracyclo[8.7.0.0^{2,7}.0^{13,17}]heptadeca-1(10),2(7),3,5,13,15-hexaene`)**: `Cc1ccc2c(c1)C1=C(OC(c3ccccc3)c3cccn31)C(C)(C)O2` (TPSA `47.2 -> 23.4 A^2`, HBA `3 -> 2`). Replaces the essential 6-carbonitrile (`-C#N`) H-bond acceptor targeting `LYS129_A`/`SER186_A`/`NA7402_A` with a neutral isosteric 6-methyl group while preserving the exact rigid tetracyclic hydrophobic core.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`CD38` `epsilon-NAD+` Panel)**: Profile the 5 analogs + `CHEMBL38599` + negative control in the recombinant human **CD38 `epsilon-NAD+` (`1,N6-etheno-NAD+`) hydrolase/cyclase** fluorometric assay (positive control: `78c`, plus K_ATP smooth-muscle relaxant counter-screen as `CHEMBL288006`/`CHEMBL290134` show `1.37–4.08 uM` guinea-pig K_ATP activity). Comparing `CHEMBL38599` vs `CHEMBL288006` (Ph -> Me) tests whether the 12-phenyl locks the sub-angstrom MD pose (`0.931 A`) between `TRP125_A`/`TRP189_A` (`>=5-fold` drop), while removing the 6-CN anchor in the negative control is predicted to cause a **`>20-fold` potency cliff**.
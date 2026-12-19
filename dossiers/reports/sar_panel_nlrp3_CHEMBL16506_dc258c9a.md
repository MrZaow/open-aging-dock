<!-- task_key=sar_panel:nlrp3_CHEMBL16506 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL16506` (`nlrp3`)
**Reported Pocket Contacts**: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PRO352_A, TYR443_A` (`consensus = -9.256 kcal/mol`, `STABLE_BINDER`, MD RMSD `1.161 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL16506` | `44270912` | `100.0%` | `347.4` | `1.9` | `106` | `CC1([C@H](C(C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC=C(C=C3)C#N)O)C` | Parent hit (`consensus = -9.256 kcal/mol`, MD `1.161 A`). |
| Analog | `CHEMBL428688` | `44270898` | `89.4%` | `338.4` | `1.8` | `103` | `CC1([C@H](C(C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC=C(C=C3)O)O)C` | 4-CN -> 4-OH benzamide; switches distal nitrile HBA to phenolic HBD/HBA (tests `ARG578_A`/`ASP662_A`). |
| Analog | `CHEMBL508050` | `44564128` | `87.5%` | `356.8` | `2.8` | `82.4` | `CC1(C(C(C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC=C(C=C3)Cl)O)C` | 4-CN -> 4-Cl benzamide; lipophilic halogen replacing polar nitrile (ABCC9 EC50=780 nM noted). |
| Analog | `CHEMBL16602` | `9927900` | `87.5%` | `340.3` | `2.3` | `82.4` | `CC1([C@H]([C@@H](C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC=C(C=C3)F)O)C` | 4-CN -> 4-F benzamide `(3S,4R)`; compact para-F isostere probing steric fit near `TYR443_A`/`MET661_A`. |
| Analog | `CHEMBL16604` | `44270897` | `87.2%` | `322.4` | `2.2` | `82.4` | `CC1([C@H](C(C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC=CC=C3)O)C` | 4-CN -> H des-cyano benzamide; direct matched pair isolating distal nitrile contribution. |
| Analog | `CHEMBL454166` | `44564182` | `78.8%` | `366.4` | `2` | `101` | `CC1([C@H]([C@@H](C2=C(O1)C=CC(=C2)C#N)NC(=O)C3=CC4=C(C=C3)OCO4)O)C` | 4-CN-phenyl -> benzo[d][1,3]dioxole; bicyclic dioxole HBA probe in `ILE411_A`/`LEU628_A` cleft. |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`N-methyl-benzamide + 3-O-methyl ether` (`4-cyano-N-[(3S)-6-cyano-3-methoxy-2,2-dimethyl-3,4-dihydrochromen-4-yl]-N-methylbenzamide`)**: `CN(C(=O)c1ccc(C#N)cc1)C1c2cc(C#N)ccc2OC(C)(C)[C@H]1OC` (HBD `2 -> 0`, MW `375.4`). Inspired by the ChEMBL N-methyl series analog `CHEMBL16317` (doc `CHEMBL1128157`), capping both the secondary amide `NH` and the trans-3-`OH` deletes all H-bond donors targeting `ASP662_A` and `ALA227_A`/`ALA228_A` while creating a steric clash against `PRO352_A`/`TYR443_A`.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`NLRP3` ATPase / `IL-1beta` Panel)**: Test all 5 analogs + parent `CHEMBL16506` + negative control in a recombinant human **NLRP3 NACHT ATPase** assay alongside LPS/nigericin-stimulated THP-1/BMDM **`IL-1beta`** release (with `MCC950` control and an `ABCC9`/K_ATP counter-screen because `CHEMBL508050` and `CHEMBL454166` carry ~`780–810 nM` `ABCC9` activity). If `CHEMBL16604` (des-cyano) loses `>=5-fold` potency relative to `CHEMBL16506` while `CHEMBL428688` (4-OH) retains activity, the distal 4-CN anchors `ARG578_A`/`ASP662_A`; doubly capping the amide NH + 3-OH in the negative control is predicted to produce a **`>25-fold` potency cliff**.
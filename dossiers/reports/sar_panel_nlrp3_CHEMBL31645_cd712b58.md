<!-- task_key=sar_panel:nlrp3_CHEMBL31645 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL31645` (`nlrp3`)
**Reported Pocket Contacts**: `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE410_A` (`consensus = -9.994 kcal/mol`, `STABLE_BINDER`, MD RMSD `1.392 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL31645` | `44279260` | `100.0%` | `376.4` | `2.4` | `78.5` | `C1CN(CCC1N2C3=CC=CC=C3COC2=O)C(=O)C4=NC5=C(C=C4)NC=C5` | Parent hit (`consensus = -9.994 kcal/mol`, MD `1.392 A`). |
| Analog | `CHEMBL31241` | `44278929` | `69.8%` | `375.4` | `3.1` | `65.6` | `C1CN(CCC1N2C3=CC=CC=C3COC2=O)C(=O)C4=CC5=C(C=C4)NC=C5` | Azaindole -> 1H-indole-5-carbonyl; 1-atom N->CH swap deleting pyridine N4 HBA (`OXTR Ki=199.5 nM`). |
| Analog | `CHEMBL282577` | `44278944` | `68.3%` | `375.4` | `3.1` | `65.6` | `C1CN(CCC1N2C3=CC=CC=C3COC2=O)C(=O)C4=CC5=C(C=C4)C=CN5` | 1H-indole-6-carbonyl regioisomer; shifts indole NH vector toward `GLN624_A`/`GLU629_A`. |
| Analog | `CHEMBL32740` | `44279329` | `58.0%` | `389.4` | `3.5` | `65.6` | `CC1=CC2=C(N1)C=CC(=C2)C(=O)N3CCC(CC3)N4C5=CC=CC=C5COC4=O` | 2-methyl-1H-indole-5-carbonyl; steric C2-methyl adjacent to NH (`OXTR Ki=125.9 nM`). |
| Analog | `CHEMBL287067` | `44279556` | `57.1%` | `389.4` | `3.5` | `65.6` | `CC1=CNC2=C1C=C(C=C2)C(=O)N3CCC(CC3)N4C5=CC=CC=C5COC4=O` | 3-methyl-1H-indole-5-carbonyl; C3-methyl probe in `ILE411_A`/`LEU628_A`/`MET661_A` subpocket. |
| Analog | `CHEMBL31691` | `44279348` | `53.6%` | `376.4` | `3.4` | `63` | `C1CN(CCC1N2C3=CC=CC=C3COC2=O)C(=O)C4=CC5=C(C=C4)C=CO5` | 1-benzofuran-6-carbonyl; O-for-NH swap ablating the sole H-bond donor (`HBD 1 -> 0`). |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`N-methyl-azaindole + des-carbonyl 3,1-benzoxazine` (`(1-(1,4-dihydro-2H-benzo[d][1,3]oxazin-1-yl)piperidin-4-yl)(1-methyl-1H-pyrrolo[3,2-b]pyridin-5-yl)methanone`)**: `Cn1ccc2ccc(C(=O)N3CCC(N4COCc5ccccc54)CC3)cc21` (HBD `1 -> 0`, MW `376.5`). Simultaneously N-methylating the pyrrolo[3,2-b]pyridine NH donor (`GLU629_A`/`GLN624_A` contact) and deleting the benzoxazin-2-one `C=O` acceptor (`ARG578_A`/`ALA228_A` contact) eliminates the two primary polar anchors while preserving the tricyclic geometry.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`NLRP3` ATPase / `IL-1beta` Panel)**: Evaluate the 5-analog series + `CHEMBL31645` + negative control in the **NLRP3 NACHT ATPase** and THP-1 **`IL-1beta`** assays, paired with a human **Oxytocin receptor (`OXTR`)** counter-screen (parent `CHEMBL31645` has `OXTR Ki = 794 nM`; `CHEMBL32740` has `126 nM`). Comparing `CHEMBL31645` (azaindole, HBD 1/HBA 4) vs `CHEMBL31241` (indole, HBA 3) vs `CHEMBL31691` (benzofuran, HBD 0) decouples pyridine-N4 from pyrrole-NH binding: loss of the pyrrole NH in `CHEMBL31691` predicts a `>=10-fold` drop and the doubly ablated negative control predicts a **`>30-fold` potency cliff**.
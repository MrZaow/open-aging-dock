<!-- task_key=sar_panel:cd38_CHEMBL125516 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL125516` (`cd38`)
**Reported Pocket Contacts**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A` (`consensus = -10.835 kcal/mol`, `STABLE_BINDER`, MD RMSD `2.821 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL125516` | `11727420` | `100.0%` | `336.3` | `1.5` | `105` | `C1=CC=C2C(=C1)C3=C(C(=O)C4=CC=CC(=C4O3)CC(=O)O)NC(=O)N2` | Parent hit (`consensus = -10.835 kcal/mol`, MD `2.821 A`). |
| Analog | `CHEMBL436593` | `10860674` | `68.5%` | `337.3` | `2.1` | `102` | `C1=CC=C2C(=C1)C3=C(C(=O)C4=CC=CC(=C4O3)CC(=O)O)NC(=O)O2` | Cyclic urea NH -> benzoxazepinone O; 1-atom swap testing HBD near `GLU146_A`/`ASP155_A`. |
| Analog | `CHEMBL29124` | `14612567` | `55.8%` | `330.3` | `4.1` | `63.6` | `C1=CC=C(C=C1)C2=CC=CC3=C2OC4=C(C=CC=C4C3=O)CC(=O)O` | 5-phenylxanthen-9-one-4-acetic acid; opens cyclic urea while retaining ortho-phenyl (`HBD 1`). |
| Analog | `CHEMBL280594` | `14612573` | `55.3%` | `312.27` | `1.9` | `101` | `C1=CC(=C2C(=C1)C(=O)C3=CC=CC(=C3O2)CC(=O)O)CC(=O)O` | 5-(carboxymethyl)xanthenone-4-acetic acid; swaps distal phenyl for second `-CH2CO2H` (`LYS129_A`). |
| Analog | `CHEMBL1180549` | `10935302` | `54.7%` | `295.29` | `2.2` | `89.6` | `C1=CC=C(C=C1)C2=C(C(=O)C3=CC=CC(=C3O2)CC(=O)O)N` | 3-aminoflavone-8-acetic acid; ring-opened flavone retaining C3 `-NH2` H-bond donor. |
| Analog | `CHEMBL28715` | `161881` | `52.9%` | `254.24` | `2.4` | `63.6` | `C1=CC=C2C(=C1)C(=O)C3=CC=CC(=C3O2)CC(=O)O` | Xanthenone-4-acetic acid; minimal tricyclic acid core deleting the distal phenyl ring. |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`Methyl ester + N,N'-dimethylated cyclic urea` (`methyl 2-(5,7-dimethyl-6,8-dioxo-5,7-dihydrochromeno[3,2-d][1,3]benzodiazepin-12-yl)acetate`)**: `COC(=O)Cc1cccc2c(=O)c3c(oc12)-c1ccccc1N(C)C(=O)N3C` (HBD `3 -> 0`, MW `378.4`). Esterifying the carboxylic acid removes the anionic/H-bond anchor at `LYS129_A`/`SER186_A`/`NA7402_A`, while N,N'-dimethylation caps both cyclic urea NH donors required for `GLU146_A`/`ASP155_A` recognition.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`CD38` `epsilon-NAD+` Panel)**: Profile the 5 matched analogs + `CHEMBL125516` + negative control in the **CD38 `epsilon-NAD+` hydrolase/cyclase** panel (benchmark: `78c`, buffered at pH 7.4 and pH 5.5 to probe carboxylate ionization). If `CHEMBL436593` (one urea NH -> O) matches parent while `CHEMBL29124` (no urea NH) drops `>=5-fold`, the remaining cyclic urea `NH` directly engages `GLU146_A`/`ASP155_A`; comparing `CHEMBL29124` vs `CHEMBL28715` measures the `TRP125_A`/`VAL185_A` contribution of the distal phenyl, and capping all 3 donors in the negative control predicts a **`>30-fold` potency cliff**.
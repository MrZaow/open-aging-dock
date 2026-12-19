<!-- task_key=sar_panel:cd38_CHEMBL4436464 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL4436464` (`cd38`)
**Reported Pocket Contacts**: `GLU146_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A` (`consensus = -10.72 kcal/mol`, `STABLE_BINDER`, MD RMSD `2.876 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL4436464` | `20882182` | `100.0%` | `405.4` | `2.9` | `74.6` | `CC1=CC2=C(C=C1)OCC3=C2N(N=C3)CC(=O)NC(C)C4=CC5=C(C=C4)OCCO5` | Parent hit (`consensus = -10.72 kcal/mol`, MD `2.876 A`). |
| Analog | `CHEMBL1537646` | `3237542` | `62.3%` | `244.25` | `1.5` | `64.4` | `CC1=CC2=C(C=C1)OCC3=C2N(N=C3)CC(=O)O` | Truncated `(8-methylchromeno[4,3-c]pyrazol-1-yl)acetic acid`; deletes entire benzodioxane-ethylamide tail. |
| Analog | `CHEMBL1459718` | `5309316` | `61.6%` | `365.4` | `3.1` | `69.3` | `CC1=CC2=C(C=C1)OCC3=C2N(N=C3)CC(=O)NC(C)CCC4=CC=CO4` | Benzodioxane -> 2-(furan-2-yl)ethyl; preserves chiral alpha-methyl amide with flexible furan. |
| Analog | `CHEMBL592327` | `45489301` | `57.5%` | `344.4` | `2.5` | `79.9` | `CC1=CC2=C(C=C1)OCC3=C2N(N=C3)CC(=O)NC4=CC=CC(=C4)C#N` | 3-cyanophenyl anilide; rigidifies amide linker and swaps dioxane for meta-CN HBA (`THR221_A`). |
| Analog | `CHEMBL1555428` | `16010600` | `56.9%` | `363.4` | `3.1` | `65.4` | `CCOC1=CC=C(C=C1)NC(=O)CN2C3=C(COC4=C3C=C(C=C4)C)C=N2` | 4-ethoxyphenyl anilide; opens benzodioxane to acyclic 4-OEt and removes alpha-methyl stereocenter. |
| Analog | `CHEMBL1565100` | `5307274` | `56.8%` | `417.5` | `2.7` | `62.6` | `CC1=CC2=C(C=C1)OCC3=C2N(N=C3)CC(=O)NC4=CC=CC=C4N5CCN(CC5)C` | 2-(4-methylpiperazin-1-yl) anilide; adds basic amine probing electrostatic bridge to `GLU146_A`. |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`N-methyl-acetamide + de-dioxaned phenylethyl` (`N-methyl-2-(8-methyl-1,4-dihydrochromeno[4,3-c]pyrazol-1-yl)-N-(1-phenylethyl)acetamide`)**: `Cc1ccc2c(c1)-c1c(cnn1CC(=O)N(C)C(C)c1ccccc1)CO2` (HBD `1 -> 0`, MW `361.4`). N-methylating the amide deletes the sole H-bond donor to `GLU146_A`/`SER186_A`, and stripping the 1,4-benzodioxane oxygens removes both H-bond acceptors targeting `LYS190_A`/`THR221_A`/`NA7402_A`.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`CD38` `epsilon-NAD+` Panel)**: Profile the 5 analogs + `CHEMBL4436464` + negative control in the **CD38 `epsilon-NAD+` hydrolase/cyclase** enzyme panel (benchmark: `78c`; include a `CYP1A2` check since fragment `CHEMBL1537646` showed `794 nM` CYP1A2 AC50). Comparing `CHEMBL4436464` vs `CHEMBL1537646` (acid truncation) and `CHEMBL1555428` (acyclic 4-OEt anilide) tests whether the chiral benzodioxane-ethyl motif is essential for `TRP125_A`/`TRP189_A`/`VAL185_A`/`VAL225_A` engagement, while `CHEMBL1565100` tests if a basic piperazine gains potency via `GLU146_A`; the N-Me/des-dioxane negative control is predicted to show a **`>25-fold` potency cliff**.
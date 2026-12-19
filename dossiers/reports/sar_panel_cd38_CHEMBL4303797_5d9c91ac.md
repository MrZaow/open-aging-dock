<!-- task_key=sar_panel:cd38_CHEMBL4303797 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL4303797` (`cd38`)
**Reported Pocket Contacts**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A` (`consensus = -10.896 kcal/mol`, `STABLE_BINDER`, MD RMSD `2.295 A`).

### 1. Matched Close Analogs (ChEMBL `/similarity` + PubChem PUG-REST)
| Role | ChEMBL ID | PubChem CID | Tanimoto (%) | MW | XLogP | TPSA (A^2) | Isomeric/Canonical SMILES | Matched SAR Perturbation |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Parent Lead** | `CHEMBL4303797` | `76312691` | `100.0%` | `430.9` | `2.6` | `92.7` | `CC1=C2C(=NN1CC(=O)NCC3=CC=C(C=C3)Cl)C4=CC=CC=C4S(=O)(=O)N2C` | Parent hit (`consensus = -10.896 kcal/mol`, MD `2.295 A`). |
| Analog | `CHEMBL2282222` | `76323567` | `85.7%` | `410.5` | `2.4` | `92.7` | `CC1=CC=C(C=C1)CNC(=O)CN2C(=C3C(=N2)C4=CC=CC=C4S(=O)(=O)N3C)C` | 4-Cl -> 4-Me benzyl; isosteric lipophilic swap removing halogen sigma-hole. |
| Analog | `CHEMBL2282214` | `76309012` | `82.8%` | `414.5` | `2.1` | `92.7` | `CC1=C2C(=NN1CC(=O)NCC3=CC=C(C=C3)F)C4=CC=CC=C4S(=O)(=O)N2C` | 4-Cl -> 4-F benzyl; compact electronegative para-F probe (`XLogP 2.1`). |
| Analog | `CHEMBL2282219` | `76319913` | `80.0%` | `426.5` | `2` | `102` | `CC1=C2C(=NN1CC(=O)NCC3=CC=C(C=C3)OC)C4=CC=CC=C4S(=O)(=O)N2C` | 4-Cl -> 4-OMe benzyl; adds para-HBA oxygen probing `LYS190_A`/`THR221_A` (`TPSA 102`). |
| Analog | `CHEMBL2282212` | `76312689` | `76.7%` | `430.9` | `2.6` | `92.7` | `CC1=C2C(=NN1CC(=O)NCC3=CC=CC=C3Cl)C4=CC=CC=C4S(=O)(=O)N2C` | 4-Cl -> 2-Cl benzyl regioisomer; ortho halogen steric walk near `TRP125_A`/`TRP189_A`. |
| Analog | `CHEMBL2282225` | `76327140` | `76.3%` | `416.9` | `2.7` | `92.7` | `CC1=C2C(=NN1CC(=O)NC3=CC=C(C=C3)Cl)C4=CC=CC=C4S(=O)(=O)N2C` | 4-Cl-benzyl -> 4-Cl-phenyl anilide; deletes benzylic `-CH2-` linker (`rtb 4 -> 3`). |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **`N-methyl-acetamide tertiary amide analog` (`N-[(4-chlorophenyl)methyl]-2-(3,4-dimethyl-5,5-dioxopyrazolo[4,3-c][1,2]benzothiazin-2-yl)-N-methylacetamide`)**: `Cc1c2c(nn1CC(=O)N(C)Cc1ccc(Cl)cc1)-c1ccccc1S(=O)(=O)N2C` (HBD `1 -> 0`, MW `444.9`). N-methylating the acetamide nitrogen deletes the sole H-bond donor anchoring `GLU146_A`/`ASP155_A` and enforces a cis/trans steric twist that disrupts alignment of the 4-chlorobenzyl ring between `TRP125_A` and `TRP189_A`.

### 3. Testable Potency-Cliff Hypothesis
- **Testable Potency-Cliff Hypothesis (`CD38` `epsilon-NAD+` Panel)**: Run all 5 high-similarity matched pairs (`76.3–85.7%` Tanimoto) + `CHEMBL4303797` + negative control in the **CD38 `epsilon-NAD+` hydrolase/cyclase** enzyme panel (benchmark: `78c`). Comparing `CHEMBL4303797` (4-Cl benzyl) vs `CHEMBL2282225` (anilide, `-CH2-` deletion) and `CHEMBL2282212` (2-Cl) defines the exact vector from the `GLU146_A`/`SER186_A` acetamide anchor to the `TRP125_A`/`TRP189_A` hydrophobic clamp, while `CHEMBL2282219` (4-OMe) probes polar reach toward `LYS190_A`/`THR221_A`. Ablating the amide NH in the negative control predicts a **`>25-fold` potency cliff**.
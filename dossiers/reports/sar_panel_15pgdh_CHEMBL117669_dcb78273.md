<!-- task_key=sar_panel:15pgdh_CHEMBL117669 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL117669` (`CHEMBL117669`, `CID 44343631`)
- **Parent Structure**: `CC(/C=C/c1ccc(OCc2cccc(C(F)(F)F)c2)cc1)n1oc(=O)[nH]c1=O` (MW `406.4`, TPSA `67.9 A^2`, XLogP `4.6`, HBD `1`, HBA `4`)
- **Docking & MD Context**: `consensus = -10.402 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.152 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL444795` | `CID 44343630` (PubChem indexed) | `68.3%` | `407.2` / `67.9` / `5` | `CC(/C=C/C1=CC=C(C=C1)OCC2=CC(=C(C=C2)Cl)Cl)N3C(=O)NC(=O)O3` | `3-(CF3)benzyl` -> `3,4-dichlorobenzyl` — Preserves core & warhead; compares Cl2 vs CF3 electronics in `ILE190_A` / `ILE194_A` |
| `CHEMBL266874` | `CID 11799166` (PubChem indexed) | `57.1%` | `487.4` / `93.9` / `5.1` | `CC1=C(N=C(O1)C2=CC=C(C=C2)C(F)(F)F)COC3=CC=CC(=C3)/C=C/C(C)N4C(=O)NC(=O)O4` | Meta-styryl core with `4-Me-2-(4-CF3-Ph)oxazol-5-ylmethoxy` — Extended biaryl-oxazole arm probing deep hydrophobic exit (`LEU191_A` / `ILE210_A`) |
| `CHEMBL116405` | `CID 44343829` (PubChem indexed) | `55.2%` | `460.3` / `67.9` / `5.1` | `C1=CC(=CC=C1/C=C/CN2C(=O)NC(=O)O2)OCC3=CC(=CC(=C3)C(F)(F)F)C(F)(F)F` | Des-methyl allylic `-CH2-` + `3,5-bis(CF3)benzyl` — Deletes chiral alpha-Me next to oxadiazolidinedione + adds second CF3 |
| `CHEMBL116137` | `CID 10482360` (PubChem indexed) | `51.4%` | `538.4` / `67.9` / `6.8` | `C1=CC=C(C=C1)C(CCC2=CC=C(C=C2)OCC3=CC(=CC(=C3)C(F)(F)F)C(F)(F)F)N4C(=O)NC(=O)O4` | Saturates `C=C` -> `-CH2CH2-`, alpha-Me -> Ph, `3,5-bis(CF3)` — Removes alkene rigidity and probes bulky alpha-phenyl tolerance near `NAD302_A` |
| `CHEMBL414010` | `CID 10623580` (PubChem indexed) | `47.5%` | `453.9` / `93.9` / `4.9` | `CC1=C(N=C(O1)C2=CC=C(C=C2)Cl)COC3=CC=CC(=C3)/C=C/C(C)N4C(=O)NC(=O)O4` | Meta-styryl core with `4-Me-2-(4-Cl-Ph)oxazol-5-ylmethoxy` — Matched `4-CF3 -> 4-Cl` pair with `CHEMBL266874` across `PHE185_A` / `MET143_A` |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **(E)-4-methyl-2-(4-(4-((3-(trifluoromethyl)benzyl)oxy)phenyl)but-3-en-2-yl)-1,2,4-oxadiazolidine-3,5-dione**
- **RDKit-Validated SMILES**: `CC(/C=C/c1ccc(OCc2cccc(C(F)(F)F)c2)cc1)n1oc(=O)n(C)c1=O` (MW `420.39`, TPSA `66.4 A^2`, cLogP `4.01`, HBD `1 -> 0`)
- **Mechanistic Rationale**: N4-methylation of the `1,2,4-oxadiazolidine-3,5-dione` warhead (`HBD 1 -> 0`, `TPSA 67.9 -> 66.4 A^2`) neutralizes its acidic NH (`pKa ~5-6`), ablating electrostatic/H-bond engagement with `GLN148_A` and `NAD302_A` while leaving the styryl and `3-(CF3)benzyl` ether scaffold unchanged.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, N4-methylation is predicted to induce a `>=30-fold` potency cliff by neutralizing the acidic oxadiazolidinedione anchor (`GLN148_A`/`NAD302_A`). Parallel profiling of `CHEMBL444795` (`3,4-diCl`), `CHEMBL116405` (des-Me allylic), `CHEMBL116137` (saturated alpha-Ph), and oxazoles `CHEMBL266874`/`CHEMBL414010` maps allylic rigidity and `ILE190_A`/`ILE210_A` subpocket volume.
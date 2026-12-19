<!-- task_key=sar_panel:15pgdh_CHEMBL57515 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL57515` (`CHEMBL57515`, `CID 15052914`)
- **Parent Structure**: `O=c1cnn(-c2ccc(Cc3ccc(Cl)cc3)c(Cl)c2)c(=O)[nH]1` (MW `348.2`, TPSA `61.8 A^2`, XLogP `4`, HBD `1`, HBA `3`)
- **Docking & MD Context**: `consensus = -10.488 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.064 A`
- **Reported `15pgdh` Pocket Residues**: `GLN147_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, PHE185_A, SER138_A, SER248_A, THR246_A, TYR217_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL57212` | `CID 15052913` (133648-80-3; Des-cyano diclazuril) | `73.9%` | `382.6` / `61.8` / `4.6` | `C1=CC(=CC=C1CC2=C(C=C(C=C2Cl)N3C(=O)NC(=O)C=N3)Cl)Cl` | Des-cyano diclazuril (`CAS 133648-80-3`); adds second ortho-Cl flanking the CH2 bridge — Tests orthogonal biaryl twist and steric packing in `ILE210_A` / `LEU139_A` / `PHE185_A` |
| `CHEMBL313105` | `CID 3500861` (AKOS024344726; ST50564964) | `63.6%` | `258.06` / `61.8` / `2.1` | `C1=CC(=C(C=C1N2C(=O)NC(=O)C=N2)Cl)Cl` | `AKOS024344726`; truncates entire 4-chlorobenzyl ring -> 3,4-dichloro core — Measures binding contribution of the distal chlorobenzyl anchor (`MET213_A` / `ILE210_A`) |
| `CHEMBL6222` | `CID 161969` (CP 25415; CP-25415) | `62.7%` | `362.2` / `78.8` / `3.4` | `C1=CC(=CC=C1C(=O)C2=C(C=C(C=C2)N3C(=O)NC(=O)C=N3)Cl)Cl` | `CP 25415` (`CAS 38571-19-6`); replaces `-CH2-` bridge with `-C(=O)-` — Probes carbonyl H-bond acceptance (`GLN147_A`/`SER138_A`) and altered diaryl dihedral |
| `CHEMBL27585` | `CID 44276365` (PubChem indexed) | `60.8%` | `366.2` / `87.1` / `4.2` | `C1=CC(=CC=C1SC2=C(C=C(C=C2)N3C(=O)NC(=O)C=N3)Cl)Cl` | Replaces `-CH2-` bridge with `-S-` thioether — Probes C-S-C angle and sulfur polarizability against `MET213_A` / `PHE185_A` |
| `CHEMBL6226` | `CID 12846614` (PubChem indexed) | `60.8%` | `293.32` / `61.8` / `3.1` | `CC1=C(C=CC(=C1)N2C(=O)NC(=O)C=N2)CC3=CC=CC=C3` | Replaces both chlorines with `3-Me` + unsubstituted benzyl — Tests whether dual `-Cl` halogens drive pocket hydrophobicity vs dipole alignment |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **N4-methyl-2-(3-chloro-4-(4-chlorobenzyl)phenyl)-1,2,4-triazine-3,5(2H,4H)-dione**
- **RDKit-Validated SMILES**: `Cn1c(=O)cnn(-c2ccc(Cc3ccc(Cl)cc3)c(Cl)c2)c1=O` (MW `362.22`, TPSA `56.9 A^2`, cLogP `2.83`, HBD `1 -> 0`)
- **Mechanistic Rationale**: N4-methylation caps the acidic imide `N4-H` donor (`HBD 1 -> 0`, `TPSA 61.8 -> 56.9 A^2`) of the 1,2,4-triazine-3,5-dione warhead, abolishing polar/anionic H-bonding to catalytic/pocket `SER138_A`, `GLN147_A`, `THR246_A`, and `SER248_A` while adding steric bulk at the polar recognition face.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In a `15-PGDH` fluorometric NADH/PGE2 enzyme panel (recombinant human 15-PGDH, `NAD+` + `PGE2`, `Ex 340 nm / Em 460 nm`, benchmarked against `SW033291`), `N4`-methylation and 4-chlorobenzyl truncation (`CHEMBL313105`) are predicted to trigger a `>=20-fold` potency cliff (loss of inhibition), demonstrating dual requirement for the acidic triazinedione NH (`SER138_A`/`THR246_A`) and the distal chlorobenzyl fill (`ILE210_A`/`MET213_A`/`PHE185_A`). Comparing `CHEMBL57515` (`-CH2-`) vs `CHEMBL6222` (`-C=O-`) and `CHEMBL57212` (extra ortho-Cl) resolves whether diaryl twist or linker HBA optimizes IC50.
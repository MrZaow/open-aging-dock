<!-- task_key=sar_panel:15pgdh_CHEMBL111748 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL111748` (`CHEMBL111748`, `CID 11724392`)
- **Parent Structure**: `COc1ccc2cccc(CCNC(=O)CCc3ccccc3)c2c1` (MW `333.4`, TPSA `38.3 A^2`, XLogP `4.6`, HBD `1`, HBA `2`)
- **Docking & MD Context**: `consensus = -10.261 kcal/mol`, `md_verdict = STABLE_BINDER`, `RMSD = 1.098 A`
- **Reported `15pgdh` Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`

### 1. Matched Close Analogs (ChEMBL Similarity + PubChem PUG-REST)
| ChEMBL ID | PubChem CID / Index | ChEMBL Sim | MW / TPSA / XLogP | Isomeric/Canonical SMILES | Structural Delta & Pocket Probe |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `CHEMBL324078` | `CID 9997839` (PubChem indexed) | `87.8%` | `347.4` / `38.3` / `5` | `COC1=CC2=C(C=CC=C2CCNC(=O)CCCC3=CC=CC=C3)C=C1` | Phenethylamide -> phenylbutanamide (`C2 -> C3` linker) — Tests distal phenyl reach in `PHE185_A` / `ILE190_A` / `ILE194_A` |
| `CHEMBL37721` | `CID 3071629` (DTXSID10160467; RefChem:324066) | `81.6%` | `319.4` / `38.3` / `4.3` | `COC1=CC2=C(C=CC=C2CCNC(=O)CC3=CC=CC=C3)C=C1` | Phenethylamide -> phenylacetamide (`C2 -> C1` linker) — Contracts linker by 1 carbon to tighten phenyl-naphthyl separation |
| `CHEMBL3236044` | `CID 90670895` (PubChem indexed) | `79.6%` | `301.34` / `75.6` / `2.1` | `COC1=CC2=C(C=CC=C2CCNC(=O)CCC(=O)O)C=C1` | Replaces distal phenyl with `-COOH` (succinamic acid) — Swaps hydrophobic phenyl for anion probing `GLN148_A` / `NAD302_A` polarity |
| `CHEMBL290493` | `CID 3071652` (138112-99-9; DTXSID70160488) | `79.2%` | `271.35` / `38.3` / `3.5` | `CCCC(=O)NCCC1=CC=CC2=C1C=C(C=C2)OC` | `CAS 138112-99-9`; truncates phenethyl to `n-propyl` — Deletes distal phenyl to measure pi-stacking contribution at `PHE185_A` / `LEU191_A` |
| `CHEMBL1946222` | `CID 57381327` (PubChem indexed) | `77.6%` | `273.33` / `58.6` / `2` | `COC1=CC2=C(C=CC=C2CCNC(=O)CCO)C=C1` | Replaces distal phenyl with `2-hydroxyethyl` — Introduces terminal alcohol HBD (`TPSA 58.6 A^2`) probing polar tolerance |

### 2. Structure-Activity Negative-Control Analog Hypothesis
- **Designed Negative Control**: **N-(2-(7-methoxynaphthalen-1-yl)ethyl)-N-methyl-3-phenylpropanamide**
- **RDKit-Validated SMILES**: `COc1ccc2cccc(CCN(C)C(=O)CCc3ccccc3)c2c1` (MW `347.46`, TPSA `29.5 A^2`, cLogP `4.48`, HBD `1 -> 0`)
- **Mechanistic Rationale**: N-methylation caps the sole amide NH H-bond donor in the entire molecule (`HBD 1 -> 0`, `TPSA 38.3 -> 29.5 A^2`), abolishing H-bond donation to `GLN148_A` / `NAD302_A` / `GLY184_A` and introducing a cis-rotamer/steric clash within the `ALA140_A` / `LEU139_A` channel.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Enzyme Panel)
- **Assay & Cliff Prediction**: In the `15-PGDH` fluorometric NADH/PGE2 enzyme panel, the N-methyl tertiary amide negative control and phenyl-deleted `CHEMBL290493` (`n-Pr`) are predicted to exhibit `>=15-fold` and `>=5-fold` potency losses, respectively, establishing whether both the central amide NH (`GLN148_A`/`NAD302_A`) and distal phenyl pi-stacking (`PHE185_A`/`LEU191_A`) drive binding, while `CHEMBL3236044` (`-COOH`) tests polar salt-bridge capture.
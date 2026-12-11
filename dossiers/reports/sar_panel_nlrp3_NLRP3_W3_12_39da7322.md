<!-- task_key=sar_panel:nlrp3_NLRP3_W3_12 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `NLRP3_W3_12` (`furo-tetrazole chromane-amide`)
**Reported Pocket Contacts**: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE575_A, THR439_A, TYR443_A, TYR632_A, VAL414_A` (`consensus = -9.160 kcal/mol`, `STABLE_EXPLICIT`).

### 1. Matched Commercial / ChEMBL Analogs (PubChem `fastsimilarity_2d`)
1. **Pranlukast (`CID 4887`, `CAS 103177-37-3`)**: `C1=CC=C(C=C1)CCCCOC2=CC=C(C=C2)C(=O)NC3=CC=CC4=C3OC(=CC4=O)C5=NNN=N5` — FDA-approved/commercial chromone-tetrazole-benzamide benchmark.
2. **`CID 115100` (`CAS 913692-28-1`)**: `C1=CC=C(C=C1)CCCCOC2=CC=C(C=C2)C(=O)NC3=CC4=C(C=C3)C(=O)C=C(O4)C5=NNN=N5` — 6-amide regioisomer of pranlukast.
3. **`CHEMBL312105` (`CID 13997719`)**: `CCCCCCOC1=CC=C(C=C1)C(=O)NC2=CC=CC3=C2OC(=CC3=O)C4=NNN=N4` — hexyloxy chromone-tetrazole-amide.
4. **`CHEMBL83797` (`CID 13997720`)**: `CCCCCCCOC1=CC=C(C=C1)C(=O)NC2=CC=CC3=C2OC(=CC3=O)C4=NNN=N4` — heptyloxy chain-extension probe.
5. **`CHEMBL354129` (`CID 13997757`)**: `CCCCC=CCOC1=CC=C(C=C1)C(=O)NC2=CC=CC3=C2OC(=CC3=O)C4=NNN=N4` — alkene-tethered hydrophobic probe.

### 2. Matched Negative-Control Analog
- **`N-methyltetrazole + N-methylamide analog`**: `Cc1oc(-c2nnn(C)n2)cc1C(=O)N(C)c1ccc2c(c1)CCC(C)(C)O2` — neutralizes the acidic tetrazole salt-bridge to **`ARG578_A`** (`pKa ~ 4.5` -> neutral) and deletes the amide NH H-bond to `ASP662_A`/`THR439_A`.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: The acidic tetrazole of `NLRP3_W3_12` forms an electrostatic anchor with **`ARG578_A`** inside the NACHT Walker-B/allosteric pocket while the `2,2-dimethylchroman` fills the hydrophobic `ILE411`/`LEU628`/`MET661` subpocket. Methylating the tetrazole (`negative control`) is predicted to cause a **`>30-fold` potency cliff**, whereas comparing vs commercial **pranlukast (`CAS 103177-37-3`)** tests whether the flipped chroman-amide vector beats linear chromone-tetrazoles.
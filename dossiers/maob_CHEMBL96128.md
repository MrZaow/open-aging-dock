### Identity & Structural Profile
- **Compound**: `CHEMBL96128` (PubChem `CID 10361328`, CAS `217073-77-3`, SMILES `Cc1c(C(=O)Nc2ccc(C(F)(F)F)cc2)cnn1-c1ccc(F)cc1`).
- **Target & Docking**: MAO-B (`maob`), consensus docking `-11.857 kcal/mol` near `CYS172_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU171_A, PHE168_A, PHE343_A, PRO102_A, TYR326_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Oral PK vs Unannotated Target**: Para-fluoro sibling of `CHEMBL96233` (`MW 363.31`, `ALogP = 4.59`, `0` Ro5, QED `0.69`, `PAINS = 0`, `alerts = []`, `0/6` active PubChem assays, `0` PubMed MAO-B links). ChEMBL (`CHEMBL1130610`) records **`Homo sapiens IC50 = 850.0 nM`**, `rat IC50 = 270.0 nM`, and oral exposure **`ADMET Cmax = 1,266.14 nM`**. Requires OpenMM MD trajectory, human MAO-B `IC50` verification, and target identification for the `850 nM` human readout.

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free scaffold (`QED 0.69`, oral `Cmax 1,266 nM`) requiring MD stability, direct MAO-B `IC50`, and identification of its `850 nM` human off-target.
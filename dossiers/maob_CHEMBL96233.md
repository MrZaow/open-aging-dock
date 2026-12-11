### Identity & Structural Profile
- **Compound**: `CHEMBL96233` (PubChem `CID 44327157`, SMILES `Cc1c(C(=O)Nc2ccc(C(F)(F)F)cc2)cnn1-c1cccc(F)c1`).
- **Target & Docking**: MAO-B (`maob`), consensus docking `-11.994 kcal/mol` near `CYS172_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU171_A, PHE168_A, PHE343_A, PRO102_A, TYR326_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Clean Chemistry vs Unassigned Off-Target**: Alert-free pyrazole-4-carboxamide (`MW 363.31`, `ALogP = 4.59`, `0` Ro5, QED `0.69`, `PAINS = 0`, `alerts = []`, `0/2` active PubChem assays, `0` PubMed MAO-B links). However, ChEMBL (`CHEMBL1130610`) reports **`Rattus norvegicus IC50 = 220.0 nM`** and **`Homo sapiens IC50 = 3,100.0 nM`** (a 14-fold species potency divergence typical of leflunomide-like DHODH/immunomodulator scaffolds). Requires MD run, recombinant human MAO-B `IC50`, and DHODH/teriflunomide counter-screen.

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free pyrazolecarboxamide needing MD verification, direct MAO-B `IC50` measurement, and deconvolution of its `220 nM` rat / `3.1 uM` human off-target.
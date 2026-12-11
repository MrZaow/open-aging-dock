### Identity & Structural Profile
- **Compound**: `CHEMBL4434941` (`BDBM50526777`, PubChem `CID 155510663`, SMILES `CN(C)C(=O)c1ccc(N(Cc2ccc(F)cc2)C(=O)c2ccc(O)cc2)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.788 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET143_A, MET213_A, PHE185_A, PRO144_A` (no `NAD302_A` contact).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Metabolic Enzyme Off-Target**: MW `392.43`, `ALogP = 4.08`, `0` Ro5, QED `0.71`, `PAINS = 0`, `0/4` active PubChem assays, `0` PubMed 15-PGDH links. However, ChEMBL (`CHEMBL4402524`) documents potent inhibition of mitochondrial pyruvate dehydrogenase kinases: **`PDK3 IC50 = 142.0 nM`**, **`PDK4 IC50 = 390.0 nM`**, and `PDK2 IC50 = 2,040.0 nM`. Chronic systemic `142–390 nM` PDK3/4 blockade perturbs cellular glucose-fatty acid oxidation flux; requires direct 15-PGDH `IC50` verification and metabolic selectivity profiling.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean scaffold (`QED 0.71`) lacking `NAD302_A` contact and carrying dominant `142 nM` PDK3 / `390 nM` PDK4 mitochondrial metabolic kinase activity.
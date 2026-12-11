### Identity & Structural Profile
- **Compound**: `CHEMBL57232` (`BDBM50101999`, PubChem `CID 15290839`, SMILES `N#Cc1ccc2[nH]cc(C3=CCC(NCCc4ccccc4)CC3)c2c1`).
- **Target & Docking**: 15-PGDH (`15pgdh`), consensus docking `-10.824 kcal/mol` near `ALA140_A, GLN148_A, SER138_A` (misses `NAD302_A`, MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Single-Digit nM Monoamine Transporter Off-Target**: `MW 341.46`, `ALogP = 4.81`, `0` Ro5, TPSA `51.61`, QED `0.70`, `PAINS = 0`, `0/5` active PubChem assays, `0` PubMed 15-PGDH links. ChEMBL (`CHEMBL1134143`) documents **picomolar/low-nanomolar Serotonin Transporter (`SERT`) binding (`Ki = 1.54 nM`)**. Brain-penetrant `1.54 nM` SSRI/SERT blockade carries potent central serotonergic effects (hyponatremia, bleeding/platelet serotonin depletion, serotonergic syndrome, sexual/CNS effects) far outstripping unvalidated `15pgdh` affinity.

### Verdict: REJECTED_CLINICAL_SAFETY
Ultra-potent `1.54 nM` SERT inhibitor (`CHEMBL1134143`) lacking `NAD302_A` contact or MD validation.
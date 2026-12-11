### Identity & Structural Profile
- **Compound**: `CHEMBL23822` (PubChem `CID 10045010`, SMILES `CC(=O)N[C@@H](Cc1cccc2ccccc12)C(=O)OCc1cc(C)cc(C)c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.742 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A` (no `NAD302_A` contact).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Off-Target & Ester Liability**: MW `375.47`, `ALogP = 4.25`, `0` Ro5, QED `0.66`, `PAINS = 0`, `0/3` active PubChem assays, `0` PubMed 15-PGDH links. ChEMBL (`CHEMBL1127818`) documents potent **Substance-P (NK1) receptor `IC50 = 153.0 nM`** (`NK2/NK3 > 5,000 nM`). Additionally, the hydrolytically labile `MLSMR:Ester` 3,5-dimethylbenzyl ester will cleave rapidly in plasma and lacks `NAD302_A` engagement.

### Verdict: UNCERTAIN_NEEDS_DATA
Unvalidated against 15-PGDH, lacking `NAD302_A` contact, carrying a metabolically labile benzyl ester and `153 nM` NK1 receptor pharmacology.
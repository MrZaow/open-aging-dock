### Identity & Structural Profile
- **Compound**: `CHEMBL28751` (`BDBM50034412`, PubChem `CID 10383833`, SMILES `CC(=O)Nc1ccc2ccc(S(=O)(=O)Nc3onc(C)c3C)cc2c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.367 kcal/mol`, MD **`STABLE_BINDER`**, contacting `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Clean Off-Target Profile**: MW `359.41`, `ALogP = 3.20`, `0` Ro5 violations, TPSA `101.30`, **QED `0.74`**, `PAINS = 0` (`MLSMR:Hetero_hetero` dimethylisoxazole flag), `0` hERG records, `0/2` active PubChem assays, `0` PubMed 15-PGDH hits. ChEMBL (`CHEMBL1128243`) shows only ultra-weak **Endothelin-1 receptor `IC50 = 42,000.0 nM`** (`42 uM`).
- **Metabolic Genotoxicity Caveat**: The `CC(=O)Nc1ccc2ccc(...)` substituent is an **N-acetyl-2-naphthylamine**; hepatic amidase deacetylation could unmask a mutagenic 2-aminonaphthalene derivative unless blocked electronically/sterically. Requires Ames mutagenicity + hepatocyte S9 deacetylation test alongside recombinant 15-PGDH IC50 assay.

### Verdict: UNCERTAIN_NEEDS_DATA
Favorable QED (`0.74`) and selective ChEMBL profile (`42 uM` ET-1 only), contingent on negative Ames/deacetylation liability for the N-acetyl-2-naphthylamine moiety.
### Identity & Structural Profile
- **Compound**: `CHEMBL27187` (`BDBM50034429`, PubChem `CID 10067008`, SMILES `CC(=O)Nc1ccc2c(S(=O)(=O)Nc3onc(C)c3C)cccc2c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.801 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A, NAD301_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Regioisomer Benchmarking**: 1,5-Naphthalene isomer in the `CHEMBL28751`/`30077`/`26527` sulfonamide series (`MW 359.41`, `ALogP 3.20`, `0` Ro5, **QED `0.74`**, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed 15-PGDH links). ChEMBL (`CHEMBL1128709`) logs **Endothelin-1 receptor `IC50 = 1,300.0 nM`**. Like its siblings, requires enzymatic 15-PGDH `IC50` validation, ET-1 selectivity (`1.3 uM`), and Ames/amidase deacetylation clearance.

### Verdict: UNCERTAIN_NEEDS_DATA
High-QED (`0.74`) `STABLE_BINDER` onto `NAD301_A`, requiring 15-PGDH biochemical confirmation, ET-1 counter-screening (`1.3 uM`), and negative Ames mutagenicity.
### Identity & Structural Profile
- **Compound**: `CHEMBL4435939` (`SCHEMBL4053616`, PubChem `CID 57940898`, SMILES `N#Cc1ccc(CCc2nc3cc(-c4ccco4)cnc3[nH]2)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.119 kcal/mol`, MD `STABLE_BINDER` contacting `NAD302_A` plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, PHE185_A, PRO183_A, SER138_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Gaps**: MW `314.35`, `ALogP = 3.87`, `0` Ro5 violations, TPSA `78.50`, QED `0.62`, `PAINS = 0`, `beaker_other_alerts = []`, `0/1` active PubChem assay, `0` PubMed 15-PGDH links. ChEMBL (`CHEMBL4321816`) lists only an unspecified `Unchecked EC150 = 10.0 uM` (`10,000 nM`) entry, leaving primary pharmacology uncharacterized, and the **2-substituted furan** (`-c4ccco4`) poses known CYP-mediated reactive cis-enedione hepatotoxicity risk.

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free `STABLE_BINDER` on `NAD302_A`, requiring biochemical 15-PGDH `IC50` verification, cytotoxicity/kinase counter-screening, and furan bioisostere optimization.
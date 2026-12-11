### Identity & Structural Profile
- **Compound**: `CHEMBL4436149` (PubChem `CID 155511673`, SMILES `NC(=O)c1c(F)ccc(OCc2nn(Cc3ccc(Cl)cc3)c(=O)o2)c1F`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.08 kcal/mol`, MD `STABLE_BINDER` contacting cofactor **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Antibacterial Off-Target**: MW `395.75`, `ALogP = 2.49`, `0` Ro5 violations, TPSA `100.35`, QED `0.69`, `PAINS = 0` (`MLSMR:Beta halo carbonyl` alert). ChEMBL (`CHEMBL4387753`) records antibacterial MICs (`Bacillus subtilis 8.0 ug/mL`, `B. pumilus 32.0 ug/mL`, `S. aureus 64.0 ug/mL`), `0` nM potency entries, `0/8` active PubChem assays, `0` PubMed 15-PGDH links. Because 1,3,4-oxadiazol-2(3H)-ones can act as electrophilic serine-hydrolase modifiers and antimicrobials disrupt gut flora, enzymatic 15-PGDH `IC50` (`nM`), serine-hydrolase ABPP selectivity, and mammalian cytotoxicity checks are required.

### Verdict: UNCERTAIN_NEEDS_DATA
Polar `STABLE_BINDER` (`ALogP 2.49`) engaging `NAD302_A`, requiring experimental 15-PGDH `IC50`, oxadiazolone reactivity/microbiome safety, and mammalian tox validation.
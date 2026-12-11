### Identity & Structural Profile
- **Compound**: `CHEMBL27049` (PubChem `CID 44276106`, SMILES `C/C(=C(/Cl)C(=O)Nc1ccccc1C(=O)O)c1ccc2ccccc2c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.942 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Physicochemical & Structural Alerts**: MW `365.82`, `ALogP = 5.15` (1 Ro5 violation), QED `0.63`, PAINS `0`, but flags **`Dundee:Michael acceptor`** (beta-naphthyl alpha-chloroacrylamide electrophilic warhead) plus `Glaxo:N2 Polyenes` and `MLSMR:vinyl michael acceptor1`.
- **Bioactivity**: No quantitative nM IC50 reported (`CHEMBL1136689` Telomerase reverse transcriptase non-nM record with `standard_value = None`), `0/1` active PubChem assay, `0` PubMed links. Alpha-chloro-alpha,beta-unsaturated amides pose nonspecific thiol-alkylation, glutathione depletion, and idiosyncratic hepatotoxicity hazards alongside a lipophilic naphthalene core (`ALogP 5.15`).

### Verdict: REJECTED_CLINICAL_SAFETY
Reactive alpha-chloroacrylamide Michael acceptor (`Dundee:Michael acceptor`) and high lipophilicity (`ALogP 5.15`) make `CHEMBL27049` unsuitable for safe systemic 15-PGDH development.
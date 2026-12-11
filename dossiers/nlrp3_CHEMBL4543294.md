### Identity & Structural Profile
- **Compound**: `CHEMBL4543294` (`NCGC00281012-01`, PubChem `CID 8002736`, SMILES `O=C1COc2ccc(-c3csc(Nc4ccccc4C(F)(F)F)n3)cc2N1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.241 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU413_A, PHE575_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Direct Hepatotoxicity Catch**: Despite `MW 391.37`, `ALogP 4.90`, `0` Ro5, QED `0.67`, `PAINS = 0` (`0/14` active PubChem assays, `0` PubMed NLRP3 links), ChEMBL `non_nm_activities` (`CHEMBL4483862`) exposes acute human hepatocyte cytotoxicity: **`HepG2-CD81 HEPG2TOX ASSAY - CC50 = 5.54 uM`** and **`CC90 = 5.54 uM`**, equal to its `Plasmodium berghei IC50 = 5.54 uM` (zero therapeutic index).

### Verdict: REJECTED_CLINICAL_SAFETY
Confirmed HepG2 hepatocyte cytotoxicity (`CC50/CC90 = 5.54 uM` in `CHEMBL4483862`) disqualifies `CHEMBL4543294`.
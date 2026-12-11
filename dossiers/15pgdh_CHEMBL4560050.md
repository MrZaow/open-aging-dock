### Identity & Structural Profile
- **Compound**: `CHEMBL4560050` (`ZINC2869495`, PubChem `CID 2222580`, SMILES `Cc1ccc(Cn2nnc(-c3ccccc3C)n2)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.064 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A` (no `NAD302_A` contact).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Hepatotoxicity Catch**: Despite clean Ro5 (`MW 264.33`, `ALogP 3.01`, QED `0.73`, `PAINS = 0`, `0/23` active PubChem assays, `0` PubMed links), ChEMBL `non_nm_activities` (`CHEMBL4483862`) documents direct human hepatocyte toxicity: **`HepG2-CD81 HEPG2TOX ASSAY - CC50 = 12.5 uM`** and **`CC90 = 12.5 uM`**, identical to its `Plasmodium berghei IC50 = 12.5 uM` (zero safety margin, plus missing `NAD302_A` engagement).

### Verdict: REJECTED_CLINICAL_SAFETY
Confirmed HepG2 hepatocyte cytotoxicity (`CC50/CC90 = 12.5 uM` in `CHEMBL4483862`) with zero therapeutic selectivity index disqualifies `CHEMBL4560050`.
### Identity & Structural Profile
- **Compound**: `CHEMBL50557` (`BDBM50115074`, PubChem `CID 22393307`, SMILES `N#Cc1cccc(NC(=O)NCCCN2CCC(Cc3ccccc3F)CC2)c1`).
- **Target & Docking**: 15-PGDH (`15pgdh`), consensus docking `-10.777 kcal/mol` near `NAD302_A, ALA140_A, GLN148_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Pharmacological & hERG Watch**: `MW 394.49`, `ALogP = 4.16`, `0` Ro5, TPSA `68.16`, QED `0.69`, `PAINS = 0`, `0/1` active PubChem assay, `0` PubMed 15-PGDH links. ChEMBL (`CHEMBL1136024`) logs **`C-C chemokine receptor type 3 (CCR3) IC50 = 200.0 nM`**. Moreover, the basic piperidine-propyl-arylurea chain (`Dundee:Aliphatic long chain`) requires hERG patch-clamp profiling alongside OpenMM MD and recombinant 15-PGDH `IC50`.

### Verdict: UNCERTAIN_NEEDS_DATA
Unvalidated `NAD302_A` docking hit with dominant `200 nM` CCR3 antagonist activity and missing MD/hERG characterization.
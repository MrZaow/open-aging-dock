### Identity & Structural Profile
- **Compound**: `CHEMBL22561` (PubChem `CID 462094`, SMILES `CN(Cc1coc2nc(N)nc(N)c12)c1ccc2ccccc2c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.815 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **PAINS Alert & Genotoxic/Antifolate Liabilities**: MW `319.37`, `ALogP = 3.18`, QED `0.60`, **`beaker_pains = ['ene_five_het_C(85)']`**! Structurally a `furo[2,3-d]pyrimidine-2,4-diamine` antifolate linked to an N-methyl-2-naphthylamine (`Glaxo:N2 Polyenes` / oxidative N-demethylation risk to 2-aminonaphthalene mutagen). ChEMBL (`CHEMBL1156926`, `CHEMBL1131327`) documents **Dihydrofolate reductase (`IC50 = 14,454.4–14,800.0 nM`)** and **Bifunctional DHFR-TS (`23,442.3 nM`)** activity (`0/16` active PubChem assays, `0` PubMed 15-PGDH hits).

### Verdict: REJECTED_CLINICAL_SAFETY
Fails medicinal chemistry filter due to **`PAINS: ene_five_het_C(85)`**, 2-aminonaphthyl N-dealkylation genotoxicity hazard, and DHFR/TS antifolate cross-reactivity.
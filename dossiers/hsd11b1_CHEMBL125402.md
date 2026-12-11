### Identity & Structural Profile
- **Compound**: `CHEMBL125402` (PubChem `CID 10811507`, SMILES `Oc1[nH]nc(C(F)(F)F)c1Cc1ccc(C(F)(C(F)(F)F)C(F)(F)F)cc1`).
- **Target & Docking**: 11beta-HSD1 (`hsd11b1`), consensus docking `-10.34 kcal/mol` near `NDP501_A, TYR177_A, TYR183_A, GLY216_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Polyfluorinated Lipophilicity & Data Deficit**: Alert-free pyrazol-3-ol (`MW 410.21`, QED `0.70`, `PAINS = 0`, `alerts = []`, `0/1` active PubChem assay, `0` PubMed 11b-HSD1 links), but violates Ro5 lipophilicity (**`ALogP = 5.01`** due to the decafluoro-aryl substitution). ChEMBL (`CHEMBL1129425`) records only inactive `Mus musculus Change = 1.0%` (`0` nM potency records). Requires OpenMM MD trajectory, aqueous kinetic solubility, and recombinant human 11beta-HSD1 `IC50` (`nM`).

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free (`PAINS = 0`) polyfluorinated pyrazolol lacking MD validation, solubility, and quantitative 11beta-HSD1 potency (`ALogP 5.01`).
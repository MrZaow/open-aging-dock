### Identity & Docking Context
- **Compound**: entasobulin (`BROAD_01625`, `CHEMBL428957`, PubChem `CID 10203597`, CAS `501921-61-5`, SMILES `O=C(Nc1ccc2ncccc2c1)C(=O)c1cn(Cc2ccc(Cl)cc2)c2ccccc12`)
- **Target**: NLRP3 (`nlrp3`), consensus docking `-10.19 kcal/mol` interacting with `ALA227_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A, PHE410_A`.

### Live ChEMBL, PubChem & Literature Evidence
- **Physicochemical & Structural Alerts**: MW `439.90`, `ALogP = 5.71` (1 Ro5 violation), TPSA `63.99`, **QED `0.28`**. Beaker PAINS `0`, but triggers reactive alpha-ketoamide alerts (**Dundee:diketo group**, **BMS:alpha_dicarbonyl**, **MLSMR:Oxalyl**, `Glaxo:N2 Polyenes`).
- **Cytotoxic Anti-Mitotic Mechanism**: ChEMBL (`CHEMBL1144012`) logs potent `IC50 = 50.0 nM` (`1/1` sub-100 nM hit) reflecting its well-characterized pharmacology as an **anti-mitotic beta-tubulin polymerization inhibitor** disrupting mitotic spindles and triggering cytotoxicity/apoptosis in dividing cells (`0` PubMed NLRP3 links).

### Verdict: REJECTED_CLINICAL_SAFETY
Anti-mitotic tubulin spindle poison (`50 nM`), reactive `BMS:alpha_dicarbonyl` / `Dundee:diketo` electrophilic glyoxylamide motif, high lipophilicity (`ALogP 5.71`), and low QED (`0.28`) are unsafe for chronic NLRP3 therapy.
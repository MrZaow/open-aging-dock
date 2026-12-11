### Identity & Structural Profile
- **Compound**: `CHEMBL60499` (`BDBM50012884`, PubChem `CID 14783928`, SMILES `Cc1cc(NC(=O)C2C(=O)N3c4ccc(F)cc4Cc4cc(F)cc2c43)ns1`).
- **Target & MD**: CD38 (`cd38`), consensus docking `-10.516 kcal/mol`, MD `STABLE_BINDER` near `ASP155_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Severe Structural Alerts**: MW `397.41`, `ALogP = 4.03`, QED `0.66`, PAINS `0`, but flags **`Dundee:beta-keto/anhydride`**, **`Dundee:Sulphur-nitrogen single bond`**, **`BMS:thio_hydroxamate`**, and **`MLSMR:Dye 11`** across the planar pyrroloacridone beta-dicarbonyl isothiazole core.
- **Off-Target Pharmacology**: ChEMBL (`CHEMBL1125134`) reports **`5-Lipoxygenase IC50 = 1,400.0 nM`** and **`Cyclooxygenase IC50 = 3,500.0 nM`**, adding arachidonic-acid / GI-renal NSAID liabilities onto reactive S-N / beta-dicarbonyl and intercalator dye alerts (`0/4` active PubChem assays, `0` PubMed CD38 links).

### Verdict: REJECTED_CLINICAL_SAFETY
Multiple reactive structural alerts (`BMS:thio_hydroxamate`, `Dundee:beta-keto/anhydride`, `MLSMR:Dye 11`) plus dual 5-LOX (`1.4 uM`) / COX (`3.5 uM`) off-target inhibition disqualify `CHEMBL60499`.
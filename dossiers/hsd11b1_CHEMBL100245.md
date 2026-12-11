### Identity & Structural Profile
- **Compound**: `CHEMBL100245` (PubChem `CID 11078915`, SMILES `CC(=O)[C@H]1CC[C@]2(C)[C@@H]1CC[C@@H]1[C@@]3(C)CC[C@H](O)C(C)(C)[C@@H]3CC[C@]12C`).
- **Target & Docking**: 11beta-HSD1 (`hsd11b1`), consensus docking `-11.061 kcal/mol` contacting `NAP301_A, SER170_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Lipophilicity & Bioactivity Deficit**: `MW 360.58`, **`ALogP = 5.62` (1 Ro5 violation)**, TPSA `37.30`, QED `0.66`, `PAINS = 0` (`0/1` active PubChem assay, `0` PubMed 11b-HSD1 links). ChEMBL (`CHEMBL1146773`) records only `Mus musculus Inhibition = 12.0%` with zero `nM` enzyme data. Requires OpenMM MD validation, recombinant 11beta-HSD1 vs 11beta-HSD2 `IC50`, neurosteroid/nuclear-receptor counter-screens, and polarity improvement (`ALogP < 4`).

### Verdict: UNCERTAIN_NEEDS_DATA
Unvalidated 4,4-dimethylpregnane derivative (`ALogP 5.62`) lacking MD stability and human 11beta-HSD1 `IC50` potency data.
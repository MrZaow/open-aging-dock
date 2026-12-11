### Identity & Structural Profile
- **Compound**: `CHEMBL110733` (PubChem `CID 44337934`, SMILES `CN1C2CCC1CC(OC(=O)c1cccc3c1Cc1ccccc1-3)C2`).
- **Target & Docking**: 11beta-HSD1 (`hsd11b1`), consensus docking `-10.785 kcal/mol` near `NDP501_A, SER170_A, ALA172_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Metabolic & Off-Target Caveats**: `MW 333.43`, `ALogP = 4.04`, `TPSA = 29.54 A^2`, `HBD = 0`, QED `0.66`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed 11b-HSD1 links. ChEMBL `non_nm_activities` (`CHEMBL1125286`) records `5-HT3 receptor inhibition = 51.0%` on this tropane benzoate ester (`MLSMR:Ester`), risking plasma esterase cleavage, muscarinic/anticholinergic CNS penetration (`TPSA 29.54`), and hERG channel binding. Requires MD stability, plasma half-life, and enzymatic 11beta-HSD1 `IC50`.

### Verdict: UNCERTAIN_NEEDS_DATA
Tropane-fluorene ester (`51%` 5-HT3, `TPSA 29.54`) lacking MD validation and quantitative `nM` 11beta-HSD1 data.
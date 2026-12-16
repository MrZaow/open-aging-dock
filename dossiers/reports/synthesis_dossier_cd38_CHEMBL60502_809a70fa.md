<!-- task_key=synthesis_dossier:cd38_CHEMBL60502 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `cd38_CHEMBL60502`
### 1. Concise 2-Step Synthesis (`PubChem CID 14969533`, `BDBM50045138`)
- **Target SMILES**: `O=C(c1ccc(F)cc1)N1CCC(N2C(=O)CCc3ccccc32)CC1` (`MW 352.41`, `ALogP 3.41`, `QED 0.831`)
- **Step 1**: Commercial `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` (or reductive amination of `3-(2-aminophenyl)propanoate` + `Boc-4-piperidone` followed by lactamization and `HCl` deprotection).
- **Step 2 (Acylation)**: React with `4-fluorobenzoyl chloride` + `Et3N` in `DCM` (`0 C -> RT`, 1 h) -> quantitative amide (`>=98%` HPLC, `1H/19F NMR`). Also check screening libraries (`BDBM50045138`) for direct vial procurement.
### 2. Primary Biochemical & Counter-Screen Plan
- Human `CD38` `e-NAD+` `IC50` (`78c` control), `Vasopressin V1a` functional counter-screen (`>10x` over `1.4 uM`), and `hERG`.
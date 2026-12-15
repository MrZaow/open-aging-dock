## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ILACIRNON` (`CHEMBL2178573`, Phase `Phase 2`, Consensus `-10.449 kcal/mol`, QED `0.397`, MD `None None A`)

## Verified ChEMBL Pharmacology & Safety
- `bbw=0`, `Ro5=0`, `PSA=117.70`, `ALogP=4.37`, `inds=['Diabetic Nephropathies', 'Glomerulosclerosis, Focal Segmental', 'Diabetes Mellitus, Type 2', 'Kidney Diseases']`, `acts=[['C-C chemokine receptor type 2', 'IC50', '5.0'], ['Cytochrome P450 3A4', 'IC50', '20000.0'], ['Cytochrome P450 3A4', 'IC50', '20000.0']]`
- Blocks CCR2 (`IC50=5.0 nM`, `CYP3A4 IC50=20,000 nM`) in diabetic nephropathy/FSGS (`bbw=0`, `Ro5=0`, `PSA 117.70 A^2`), currently without OpenMM MD (`md_verdict=None`), hERG, or ROCK2 potency.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 2 CCR2 antagonist (Ilacirnon, CCR2 IC50=5.0 nM, CYP3A4 IC50=20 uM, QED 0.397) lacking ROCK2 IC50, hERG & MD validation.
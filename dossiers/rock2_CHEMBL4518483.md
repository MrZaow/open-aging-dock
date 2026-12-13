## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DANUGLIPRON` (`CHEMBL4518483`, ChEMBL `CHEMBL4518483`, PubChem CID `134611040`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-11.184 kcal/mol`, QED `0.3107`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.675 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4518483`, `CID 134611040`, `ALogP = 4.89`, `Ro5 = 1`, `PSA = 113.50 A^2`) documents **Danuglipron** as a `Glucagon-like peptide 1 receptor agonist` (`CHEMBL1784`, `EC50 = 0.71-13.0 nM`) with direct **`hERG` (`CHEMBL240`) patch-clamp inhibition (`IC50 = 2600.0, 4300.0, 5800.0, 9300.0 nM`; `69.7%` at `10 uM`, `90.0%` at `40 uM`)** overlapping human `Cmax = 5075.5 nM` (<1x margin). Disqualifying hERG cardiotoxicity liability.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oral GLP-1R agonist (Danuglipron) with severe ChEMBL hERG cardiotoxicity (IC50=2600-5800 nM vs Cmax=5075.5 nM, 90% inh at 40 uM) & DILI risk.
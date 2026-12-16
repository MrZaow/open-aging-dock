## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TALNIFLUMATE` (`CHEMBL1081506`, ChEMBL `CHEMBL1081506`, PubChem CID `48229`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.171 kcal/mol`, QED `0.6141`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.061 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=[]`, `mechs=[]`, `hERG=[['AC50', '>', '30000.0', 'nM']]`, `acts=[['Runt-related transcription factor 1/Core-binding factor subunit beta', 'Potency', None, '39810.7'], ['Ubiquitin carboxyl-terminal hydrolase 1', 'Potency', None, '15848.9'], ['Peripheral myelin protein 22', 'Potency', None, '7208.0']]`
- **Evidence**: Clean hERG (`AC50 > 30,000 nM`) and `1.061 A` `3x100 ps` MD; niflumic acid prodrug (`ALogP 4.87`) requiring direct ROCK2 IC50 and chronic COX GI/renal ulceration risk check.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 NSAID prodrug (Talniflumate/Somalgen, hERG AC50>30 uM, QED 0.6141, STABLE_BINDER 1.061 A) needing ROCK2 IC50 & COX-1/2 GI/renal margin.
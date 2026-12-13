## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SETILEUTON` (`CHEMBL2105653`, ChEMBL `CHEMBL2105653`, PubChem CID `11856170`, CAS `910656-27-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.469 kcal/mol`, QED `0.3142`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.767 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['Cytochrome P450 1A1', 'Km', '=', '6000.0'], ['Cytochrome P450 3A2', 'Km', '=', '2200.0'], ['Polyunsaturated fatty acid 5-lipoxygenase', 'IC50', '=', '65.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL2105653`, `CAS 910656-27-8`, `CID 11856170`) shows **Setileuton** (`MK-0633`) inhibits `5-lipoxygenase` (`IC50 = 65.0 nM`) alongside `CYP1A1/3A2` interaction (`QED 0.3142`, `PSA 101.39 A^2`). Clinical development for asthma/COPD/atherosclerosis was terminated due to dose-dependent hepatotoxicity (liver transaminase elevations).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Hepatotoxic 5-lipoxygenase inhibitor (Setileuton / MK-0633, 5-LOX IC50=65 nM, QED 0.3142) terminated clinically for dose-dependent liver transaminase elevations.
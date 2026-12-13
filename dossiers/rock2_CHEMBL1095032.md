## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LETAXABAN` (`CHEMBL1095032`, ChEMBL `CHEMBL1095032`, PubChem CID `11641515`, CAS `870262-90-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.747 kcal/mol`, QED `0.682`, GPU MD `UNSTABLE_EJECTED` (`1x50 ps`, `mean RMSD = 4.762 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Acute Coronary Syndrome', 'Venous Thromboembolism']`, `mechs=[['Coagulation factor X inhibitor', 'CHEMBL244']]`, `hERG=[]`, `acts=[['Coagulation factor X', 'IC50', '=', '3.5'], ['Prothrombin', 'IC50', '=', '1200.0'], ['Coagulation factor IX', 'IC50', '=', '4500.0'], ['Plasma kallikrein', 'IC50', '=', '12000.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL1095032`, `CAS 870262-90-1`, `CID 11641515`) documents **Letaxaban** (`TAK-442`) as a potent `Coagulation factor X inhibitor` (`IC50 = 3.5 nM`) indicated for `Acute Coronary Syndrome` and `Venous Thromboembolism`, coupled with `UNSTABLE_EJECTED` MD failure (`4.762 A`). Chronic anticoagulation carries unacceptable major bleeding/intracranial hemorrhage risk.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Anticoagulant Factor Xa inhibitor (Letaxaban / TAK-442, FXa IC50=3.5 nM) carrying major hemorrhage risk + UNSTABLE_EJECTED MD failure (4.762 A).
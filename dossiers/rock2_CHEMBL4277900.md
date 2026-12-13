## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CROZBACICLIB` (`CHEMBL4277900`, ChEMBL `CHEMBL4277900`, PubChem CID `129202507`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-12.228 kcal/mol`, QED `0.4677`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.754 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4277900`, `CID 129202507`, `ALogP = 6.29`, `Ro5 = 1`, `PSA = 66.30 A^2`) documents **Crozbaciclib** as a potent **`CDK6/cyclin D3` (`IC50 = 1.0 nM`), `CDK4/cyclin D1` (`IC50 = 3.0 nM`), `NIK` (`IC50 = 45.0 nM`), and `JAK3` (`IC50 = 154.0 nM`)** inhibitor for `Neoplasms`. Cell-cycle CDK and JAK3 inhibition carries severe myelosuppression and immunosuppression risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology CDK4/6/NIK/JAK3 inhibitor (Crozbaciclib, CDK6/D3 IC50=1.0 nM, CDK4/D1 IC50=3.0 nM, ALogP=6.29) for neoplasms.
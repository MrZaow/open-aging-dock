## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DALMELITINIB` (`CHEMBL3818247`, ChEMBL `CHEMBL3818247`, PubChem CID `86302574`, CAS `1637658-98-0`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-11.178 kcal/mol`, QED `0.4071`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.12 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Hepatocyte growth factor receptor', 'IC50', '=', '0.7'], ['NON-PROTEIN TARGET', 'IC50', '=', '2.0'], ['NON-PROTEIN TARGET', 'IC50', '=', '6.0'], ['NON-PROTEIN TARGET', 'IC50', '=', '7.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL3818247`, `CAS 1637658-98-0`, `CID 86302574`) documents **Dalmelitinib** as a subnanomolar `Hepatocyte growth factor receptor (c-MET)` tyrosine kinase inhibitor (`IC50 = 0.7 nM`) with `Neoplasms` indication (`QED 0.4071`, `PSA 90.44 A^2`). Chronic c-MET TKI therapy carries hepatotoxicity, peripheral edema, pneumonitis/ILD, and antineoplastic risk.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology c-MET receptor tyrosine kinase inhibitor (Dalmelitinib, MET IC50=0.7 nM, Neoplasms, QED 0.4071) carrying hepatotoxicity, edema & ILD risk.
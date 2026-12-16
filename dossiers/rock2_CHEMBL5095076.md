## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PALTIMATRECTINIB` (`CHEMBL5095076`, ChEMBL `CHEMBL5095076`, PubChem CID `155753054`, CAS `2353522-15-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.093 kcal/mol`, QED `0.4441`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.922 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL5095076`, `CAS 2353522-15-1`, `CID 155753054`) annotates **Paltimatrectinib** under `tyrosine kinase inhibitors: tropomyosin receptor kinase (TRK) inhibitors` with indication `Neoplasms` (`QED 0.4441`, `ALogP 4.55`, `PSA 51.25 A^2`). Antineoplastic TRK inhibition carries on-target CNS neurotoxicity (dizziness, ataxia, cognitive impairment), hepatotoxicity, and weight/bone liabilities incompatible with chronic longevity use.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology tropomyosin receptor kinase (TRK) inhibitor (Paltimatrectinib, CAS 2353522-15-1, Neoplasms) carrying TRK neurotoxicity & antineoplastic risk.
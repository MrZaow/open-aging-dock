## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `GSK2798745` (`CHEMBL4470585`, ChEMBL `CHEMBL4470585`, PubChem CID `71227359`, CAS `1419609-94-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.456 kcal/mol`, QED `0.6273`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.397 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Heart Failure', 'Pulmonary Edema', 'Cough', 'Macular Edema']`, `mechs=[['Transient receptor potential cation channel subfamily V member 4 antagonist', 'CHEMBL3119']]`, `hERG=[]`, `acts=[['Transient receptor potential cation channel subfamily V member 4', 'IC50', '=', '1.8'], ['Transient receptor potential cation channel subfamily V member 4', 'IC50', '=', '1.6'], ['Transient receptor potential cation channel subfamily V member 4', 'IC50', '=', '1.8'], ['Transient receptor potential cation channel subfamily V member 4', 'IC50', '=', '2.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4470585`, `CAS 1419609-94-1`, `CID 71227359`, `bbw=0`, `wd=False`, `QED 0.6273`, `Ro5=0`, `PSA 117.16 A^2`) shows **GSK2798745** potently blocks `TRPV4` (`IC50 = 1.6-2.0 nM`), well-tolerated in Phase 1/2 `Heart Failure` and `Pulmonary Edema` studies (cough/DME trials stopped strategically) with `2.397 A` MD stability. Requires `ROCK2 IC50` and `hERG` verification.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 selective TRPV4 antagonist (GSK2798745, IC50=1.6-2.0 nM, QED 0.6273, STABLE_BINDER 2.397 A, bbw=0) lacking ROCK2 IC50 & hERG data.
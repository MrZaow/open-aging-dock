## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `VEBICORVIR` (`CHEMBL4650324`, ChEMBL `CHEMBL4650324`, PubChem CID `139394142`, CAS `2090064-66-5`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.776 kcal/mol`, QED `0.6137`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.072 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Hepatitis B, Chronic']`, `mechs=[['Core antigen inhibitor', 'CHEMBL1075091']]`, `hERG=[]`, `acts=[['Hepatitis B virus', 'EC50', '=', '250.0'], ['Hepatitis B virus', 'EC50', '=', '173.0'], ['Hepatitis B virus', 'EC50', '=', '1840.0'], ['Hepatitis B virus', 'EC50', '=', '1840.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4650324`, `CAS 2090064-66-5`, `CID 139394142`, `bbw=0`, `wd=False`, `QED 0.6137`, `Ro5=0`, `PSA 105.23 A^2`) annotates **Vebicorvir** (`ABI-H0731`) as an oral `HBV core antigen inhibitor` (`EC50 = 173-1840 nM`) with generally favorable clinical tolerability (discontinued for Phase 2 triple-combo efficacy). Drifted slightly over the 3.0 A cutoff (`MARGINAL_BINDER 3.072 A`) and lacks `ROCK2 IC50` and `hERG` data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued Phase 2 HBV capsid inhibitor (Vebicorvir / ABI-H0731, QED 0.6137, MARGINAL_BINDER 3.072 A, bbw=0) lacking ROCK2 IC50, hERG & holo-pocket MD stability.
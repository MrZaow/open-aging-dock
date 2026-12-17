## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LORUNDROSTAT` (`CHEMBL5095105`, ChEMBL `CHEMBL5095105`, PubChem CID `126567187`, CAS `1820940-17-7`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-9.893 kcal/mol`, QED `0.6865`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.032 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Hypertension', 'Heart Failure', 'Renal Insufficiency, Chronic']`, `mechs=[]`, `hERG=[]`, `acts=[['Cytochrome P450 11B2, mitochondrial', 'IC50', '=', '9.0']]`
- **Evidence**: Selective CYP11B2 inhibitor (IC50=9.0 nM) trialed in Phase 3 hypertension/HF/CKD (`bbw=0`, QED 0.6865, 2.032 A MD); needs ROCK2 IC50, hERG, and hypoaldosteronism margin.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 3 aldosterone synthase inhibitor (Lorundrostat, CYP11B2 IC50=9.0 nM, QED 0.6865, STABLE_BINDER 2.032 A) needing ROCK2 IC50, hERG & electrolyte check.
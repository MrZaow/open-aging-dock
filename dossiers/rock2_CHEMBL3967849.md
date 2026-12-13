## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TINLAREBANT` (`CHEMBL3967849`, ChEMBL `CHEMBL3967849`, PubChem CID `92044505`, CAS `1821327-95-0`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.593 kcal/mol`, QED `0.7022`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.514 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Stargardt Disease', 'Macular Degeneration', 'Wet Macular Degeneration', 'Geographic Atrophy']`, `mechs=[]`, `hERG=[]`, `acts=[['Retinol-binding protein 4', 'IC50', '=', '9.116'], ['Retinol-binding protein 4', 'IC50', '=', '6.035'], ['Retinol-binding protein 4', 'IC50', '=', '5.258']]`
- **Evidence**: Potently lowers RBP4 (IC50=5.258-9.116 nM) in Phase 3 Stargardt/macular degeneration trials with clean QED (0.7022) and 1.514 A 3x100ps MD; needs ROCK2 IC50, hERG, and serum-retinol/nyctalopia safety margin.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 3 RBP4 antagonist (Tinlarebant, RBP4 IC50=5.26-9.12 nM, QED 0.7022, STABLE_BINDER 1.514 A) lacking ROCK2 IC50 & hERG data.
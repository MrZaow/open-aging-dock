## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PIKETOPROFEN` (`CHEMBL2106966`, ChEMBL `CHEMBL2106966`, PubChem CID `68801`, CAS `60576-13-8`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.903 kcal/mol`, QED `0.6996`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.085 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Arthralgia', 'Myalgia']`, `mechs=[]`, `hERG=[]`, `acts=[]`
- **Evidence**: Evaluated for arthralgia/myalgia (`bbw=0`, `QED 0.6996`, `1.085 A` MD); requires oral systemic PK verification (used mainly topically), COX-1/2 GI check, hERG, and ROCK2 IC50.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 2 NSAID picolinamide (Piketoprofen/Calmatel, QED 0.6996, PSA 59.06, STABLE_BINDER 1.085 A) needing ROCK2 IC50, COX selectivity & oral PK.
## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MOTUGIVATREP` (`CHEMBL5095073`, ChEMBL `CHEMBL5095073`, PubChem CID `137350798`, CAS `920332-28-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.861 kcal/mol`, QED `0.7329`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.116 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL5095073`, `CAS 920332-28-1`, `CID 137350798`, `bbw=0`, `wd=False`, `QED 0.7329`, `Ro5=0`, `PSA 58.56 A^2`) identifies **Motugivatrep** (`SJP-0132`) as a `vanilloid 1 (TRPV1) receptor antagonist` evaluated as a `0.3%` ophthalmic suspension for dry eye disease (`oral=False`). Holds `2.116 A` MD stability, but lacks `ROCK2 IC50`, `hERG`, systemic oral PK, and systemic TRPV1 hyperthermia/heat-sensation safety data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: TRPV1 antagonist ophthalmic candidate (Motugivatrep / SJP-0132, QED 0.7329, STABLE_BINDER 2.116 A, bbw=0) lacking ROCK2 IC50, hERG & oral PK/thermoregulation check.
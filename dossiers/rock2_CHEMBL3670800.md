## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LAZUCIRNON` (`CHEMBL3670800`, ChEMBL `CHEMBL3670800`, PubChem CID `59534386`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.933 kcal/mol`, QED `0.6395`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.601 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL3670800`, `CID 59534386`, `ALogP = 3.65`, `Ro5 = 1`, `PSA = 85.85 A^2`, `bbw=0`, `wd=False`) documents **Lazucirnon** (`AKST4290`, `ALK4290`) as a potent selective **`C-C chemokine receptor type 3` (`CCR3`) antagonist (`Ki = 3.2 nM`)** in Phase 2 trials for `Macular Degeneration` (`NCT03558061` completed), `Parkinson Disease`, `Diabetic Retinopathy` (`NCT05038020` terminated), and `Bullous Pemphigoid` (`NCT04499235` terminated). Plausible anti-inflammaging mechanism, but QED (`0.6395`) is just below the `0.65` cutoff and it lacks `ROCK2` (`CHEMBL2973`) IC50 and ChEMBL `hERG` (`CHEMBL240`) counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 CCR3 antagonist (Lazucirnon / AKST4290, Ki=3.2 nM, QED=0.6395 < 0.65, Ro5=1, STABLE_BINDER 1.601 A) — strong inflammaging rationale; needs ROCK2 IC50 & hERG.
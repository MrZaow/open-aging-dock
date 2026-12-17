## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `APINOCALTAMIDE` (`CHEMBL4217292`, ChEMBL `CHEMBL4217292`, PubChem CID `118560618`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.936 kcal/mol`, QED `0.6478`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.501 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4217292`, `CID 118560618`, `ALogP = 3.97`, `PSA = 83.60 A^2`) annotates **Apinocaltamide** as a `Voltage-gated T-type calcium channel blocker` (`Cav3.1/3.2/3.3 IC50 = 6.4-18.0 nM`) for `Epilepsy` and `Essential Tremor`, with direct **`hERG` (`CHEMBL240`) inhibition (`IC50 = 5500.0 nM` in patch-clamp; `60.0%` inhibition at `10 uM` in CHOK1 IonWorks)** versus rat `Cmax = 1900.0 nM` (<3x safety margin). Disqualifying proarrhythmic hERG liability.

## Verdict
**REJECTED_CLINICAL_SAFETY**: T-type CaV3 blocker (Apinocaltamide / ACT-709478) with direct ChEMBL hERG cardiotoxicity (IC50=5500 nM, 60% inh at 10 uM vs rat Cmax=1900 nM).
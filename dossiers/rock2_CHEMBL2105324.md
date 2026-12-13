## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PANURAMINE` (`CHEMBL2105324`, ChEMBL `CHEMBL2105324`, PubChem CID `72002`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.771 kcal/mol`, QED `0.7127`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.468 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL2105324`, `CID 72002`, `ALogP = 3.94`, `Ro5 = 0`, `PSA = 61.44 A^2`, `bbw=0`, `wd=False`) and pharmacology records identify **Panuramine** (`Wy-26,002`) as a never-marketed 1981 experimental **selective serotonin reuptake inhibitor (SSRI)**. Despite high QED (`0.7127`) and `STABLE_BINDER` MD stability (`1.468 A`), it has zero ChEMBL bioactivity, human clinical safety, `hERG` (`CHEMBL240`), or `ROCK2` (`CHEMBL2973`) data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Never-marketed experimental SSRI (Panuramine / Wy-26,002, QED=0.7127, STABLE_BINDER 1.468 A) — lacks human safety/PK, ROCK2 IC50, and hERG data.
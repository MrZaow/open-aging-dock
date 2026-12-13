## Target & Candidate Overview
- **Target**: `maob` (`CHEMBL2039`) | **Candidate**: `veliflapon` (`BROAD_04601`, ChEMBL `CHEMBL2135428`, PubChem CID `123723`, CAS `128253-31-6`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-11.863 kcal/mol`, QED `0.6577`, MD `STABLE_BINDER (RMSD 0.839 A, int -41.08 kcal/mol)`.

## Verified ChEMBL Pharmacology & Safety
- **Regulatory Metadata**: `bbw=0`, `withdrawn_flag=False`, `oral=False`, `first_approval=None`
- **Evidence**: Veliflapon (`CHEMBL2135428`, `CAS 128253-31-6`, `CID 123723`, `bbw=0`, `wd=False`, `QED 0.6577`, `PSA 59.42 A^2`) is a `5-lipoxygenase-activating protein` (`FLAP`) modulator trialed to Phase 3 (`PMID 37680719`, `42437951`) with tight `STABLE_BINDER` `maob` MD stability (`0.839 A`, `-11.863 kcal/mol`, `-41.08 kcal/mol` MM-int). Requires enzymatic `MAO-B` vs `MAO-A` IC50, `FLAP` leukotriene suppression selectivity, and `hERG` data.

## Clinical PK & Delivery Assessment
Evaluated against human oral bioavailability, primary mechanism selectivity, and chronic geroprotective safety window.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 3 oral FLAP inhibitor (DG-031, bbw=0, wd=False, QED 0.6577, STABLE_BINDER 0.839 A) lacking MAO-B IC50 and hERG/FLAP selectivity data.
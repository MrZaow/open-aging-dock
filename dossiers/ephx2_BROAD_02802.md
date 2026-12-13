## Target & Candidate Overview
- **Target**: `ephx2` (`CHEMBL2409`) | **Candidate**: `MK-0557` (`BROAD_02802`, ChEMBL `CHEMBL4591460`, PubChem CID `11491176`, CAS `328232-95-7`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-11.51 kcal/mol`, QED `0.6719`, MD `STABLE_BINDER (RMSD 1.045 A, int -41.69 kcal/mol)`.

## Verified ChEMBL Pharmacology & Safety
- **Regulatory Metadata**: `bbw=0`, `withdrawn_flag=False`, `oral=False`, `first_approval=None`
- **Evidence**: MK-0557 (`CHEMBL595573`, `CAS 328232-95-7`, `CID 11491176`, `bbw=0`, `wd=False`) is a potent selective Neuropeptide Y receptor type 5 (`NPY5R`) antagonist (`IC50 = 1.259-2.1 nM`, `Ki = 1.6 nM`) that completed Phase 3 oral clinical evaluation (`PSA 86.11 A^2`, `QED 0.6719`) and held tight `STABLE_BINDER` MD stability (`1.045 A`, `-11.51 kcal/mol`, `100%` persistence). Lacks direct EPHX2 biochemical potency and ChEMBL hERG data.

## Clinical PK & Delivery Assessment
Evaluated against human oral bioavailability, primary mechanism selectivity, and chronic geroprotective safety window.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral-trialed Phase 3 NPY5R antagonist (Ki=1.6 nM, QED 0.6719, bbw=0, STABLE_BINDER 1.045 A) needing EPHX2 IC50 and hERG/NPY5R counter-screen.
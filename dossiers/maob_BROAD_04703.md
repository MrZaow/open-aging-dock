## Target & Candidate Overview
- **Target**: `maob` (`CHEMBL2039`) | **Candidate**: `xaliproden` (`BROAD_04703`, ChEMBL `CHEMBL1512580`, PubChem CID `128919`, CAS `135354-02-8`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-13.027 kcal/mol`, QED `0.5208`, MD `STABLE_BINDER (RMSD 1.535 A, int -51.04 kcal/mol)`.

## Verified ChEMBL Pharmacology & Safety
- **Regulatory Metadata**: `bbw=0`, `withdrawn_flag=False`, `oral=False`, `first_approval=None`
- **Evidence**: Xaliproden (`CHEMBL1512580`, `CAS 135354-02-8`, `CID 128919`, `bbw=0`, `wd=False`, `QED 0.5208`) is a `5-HT1A` receptor agonist (`CHEMBL214`) trialed orally in Phase 3 AD/ALS programs (`PMID 40652712`; BSEP `IC50 = 117.1 uM`, no potent off-target cytotoxicity in ChEMBL). Ultra-low `PSA 3.24 A^2` drives strong `STABLE_BINDER` MD poses on `maob` (`-13.027 kcal/mol`, `1.535 A`, `-51.04 kcal/mol` MM-int) and `ephx2` (`-11.309 kcal/mol`, `1.916 A`), requiring enzymatic target verification and hERG/5-HT1A selectivity profiling.

## Clinical PK & Delivery Assessment
Evaluated against human oral bioavailability, primary mechanism selectivity, and chronic geroprotective safety window.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 3 CNS-penetrant 5-HT1A agonist (STABLE_BINDER maob 1.535 A / ephx2 1.916 A, bbw=0, PSA 3.24 A^2) needing target IC50 and hERG/5-HT1A counter-screen.
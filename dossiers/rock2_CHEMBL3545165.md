## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `AFACIFENACIN` (`CHEMBL3545165`, ChEMBL `CHEMBL3545165`, PubChem CID `10188853`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.413 kcal/mol`, QED `0.4729`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.236 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL3545165`, `CID 10188853`, `ALogP = 6.19`, `Ro5 = 1`, `PSA = 44.81 A^2`, `bbw=0`, `wd=False`) annotates **Afacifenacin** as a `Muscarinic acetylcholine receptor antagonist` (`CHEMBL2094109`) and `Sodium channel protein type X/XI alpha subunit blocker` (`CHEMBL5451`, `CHEMBL5167`) in Phase 2 for `Urinary Bladder, Overactive`. No `ROCK2` (`CHEMBL2973`) bioactivity or `hERG` (`CHEMBL240`) counter-screen exists in ChEMBL, and systemic muscarinic antagonism carries geriatric anticholinergic risk.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Dual muscarinic antagonist & NaV1.8/NaV1.9 blocker (Afacifenacin, ALogP=6.19, Ro5=1, QED=0.4729) for overactive bladder — lacks ROCK2 IC50, hERG screen, and anticholinergic margin.
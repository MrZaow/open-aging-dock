## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DEXETIMIDE` (`CHEMBL1908364`, ChEMBL `CHEMBL1908364`, PubChem CID `30843`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.866 kcal/mol`, QED `0.8495`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.687 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL1908364`, `CID 30843`, `ALogP = 3.27`, `Ro5 = 0`, `PSA = 49.41 A^2`, `bbw=0`, `wd=False`) documents **Dexetimide** as a potent **`Muscarinic acetylcholine receptor` antagonist (`IC50 = 3.3 nM`)** for `Parkinson Disease`. Despite high QED (`0.8495`) and `STABLE_BINDER` MD stability (`1.687 A`), nanomolar central antimuscarinic activity causes geriatric delirium, cognitive decline, and urinary retention, and it lacks `ROCK2` (`CHEMBL2973`) IC50 and `hERG` (`CHEMBL240`) data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Potent central muscarinic antagonist (Dexetimide, IC50=3.3 nM, QED=0.8495, STABLE_BINDER 1.687 A) for Parkinsonism — lacks ROCK2 IC50, hERG & anticholinergic margin.
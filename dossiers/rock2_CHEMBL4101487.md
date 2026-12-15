## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `GALICAFTOR` (`CHEMBL4101487`, `ABBV-2222`, `GLPG2222`, PubChem CID `121301049`, CAS `1918143-53-9`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.662 kcal/mol` (`conf1 = -10.455`, `conf2 = -10.869`), `max_tanimoto = 0.1939`, QED `0.3571`, `14` pocket contacts / `6` polar contacts (`ALA102_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, `LEU122_A`, `LEU123_A`, `LEU221_A`), **no OpenMM MD run yet** (`md_verdict = None`).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Primary Mechanism & Lipophilicity**: ChEMBL (`CHEMBL4101487`, `bbw=0`, `withdrawn=False`, `oral=False` flag despite oral CF Phase 2 capsule/tablet dosing, `USAN 2019` `-caftor`) annotates **Galicaftor** as a **`CFTR` (`CHEMBL4051`) positive modulator (`EC50 = 5.0 nM`, `pChEMBL = 8.30`, `87%` max activation)** for `Cystic Fibrosis`. Violates two Lipinski rules (**`Ro5 = 2`**: **`MW = 559.47`**, **`ALogP = 5.72`**), `PSA = 103.32 A^2`, `QED = 0.36`, `0` structural alerts.
- **Gaps & Analogs**: `0` `ROCK1`/`ROCK2` and `0` `hERG` (`CHEMBL240`) records in ChEMBL; all `4` profiled `>=70%` analogs (`CHEMBL4558190` `0.5 nM`, `4066196` `9.0 nM`, `4093771` `75.0 nM`, `4074654` `450.0 nM`) are selective `CFTR` modulators.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 `CFTR` modulator (`EC50 = 5.0 nM`, `Ro5 = 2`, `QED 0.357`) lacking OpenMM MD stability, `ROCK2` `IC50`, and `hERG` counter-screen data.
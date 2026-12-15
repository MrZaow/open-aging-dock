## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CINPRAZOLE` (`CHEMBL2104049`, PubChem CID `5945828`, `NSC289751`, CAS `51493-19-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.445 kcal/mol` (`conf1 = -10.597`, `conf2 = -10.293`), `max_tanimoto = 0.1905`, QED `0.3218`, `13` pocket contacts / `1` polar contact (`ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `GLY99_A`, `ILE98_A`), **no OpenMM MD run yet** (`md_verdict = None`).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Metadata & Physicochemical Profile**: ChEMBL (`CHEMBL2104049`, `bbw=0`, `withdrawn=False`, `oral=False`, USAN stem `-prazole`) annotates `MW = 464.61`, **`ALogP = 5.14` (`Ro5 = 1`)**, low **`PSA = 41.37 A^2`** (`HBD = 0`, `HBA = 5`, `RTB = 9`), and poor **`QED = 0.32`**. Flags **`Ketone` (`MLSMR`)** on its phenacyl-ethyl-benzimidazole beta-aminoketone linker.
- **Bioactivity & Analogs**: `0` ChEMBL bioactivities (`0` `ROCK1`/`ROCK2`, `0` `hERG` [`CHEMBL240`]), `0` mechanisms, `0` indications, and `1` dormant `>=70%` analog (`CHEMBL2107169` `FUPRAZOLE`, `77.05%` similarity, `max_phase = 2.0`, `0` sampled bioactivities). EuropePMC returns `0` ROCK2 hits (`5` 2006–2007 Chinese patent hits are machine-translation artifacts for unrelated *cinepazide*).

## Verdict
**UNCERTAIN_NEEDS_DATA**: Dormant Phase 2 benzimidazole-piperazine (`Cinprazole`, `NSC289751`, `ALogP 5.14`, `Ro5=1`, `QED 0.3218`, `Ketone` alert) lacking OpenMM MD, `ROCK2` `IC50`, `hERG`, and human PK/safety data.
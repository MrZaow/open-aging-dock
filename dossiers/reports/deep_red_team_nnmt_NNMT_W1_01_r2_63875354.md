<!-- task_key=deep_red_team:nnmt_NNMT_W1_01:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `NNMT_W1_01`
- **Patent / FTO**: `PubChem CID = 0`, `0` ChEMBL `>= 70%` analogs — open composition-of-matter FTO.
- **Verified RDKit & Alerts**: `MW = 208.65`, `MolLogP = 2.23`, `TPSA = 58.88 A^2`, `HBD = 2`, `HBA = 1`, `RotB = 1`, `QED = 0.742`, **`PAINS = 0`**.
- **Counter-Screen & Priority**: Clean Ro3 fragment (`LE ~ 0.63`), though docking (`-8.832 kcal/mol`) lags `NNMT_W1_08` (`-9.644 kcal/mol`) and the `2-methylindole` can undergo CYP benzylic hydroxylation/indole 2,3-oxidation (run HLM + GSH trapping and Ames alongside pending OpenMM MD).
- **Verdict**: **`CONFIRMED`** (secondary backup to `NNMT_W1_08`).
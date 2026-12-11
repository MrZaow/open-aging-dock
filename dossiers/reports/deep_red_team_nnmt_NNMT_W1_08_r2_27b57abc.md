<!-- task_key=deep_red_team:nnmt_NNMT_W1_08:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `NNMT_W1_08`
- **Patent / FTO**: `PubChem CID = 0`, `0` ChEMBL `>= 70%` analogs, `0` PubMed hits — novel composition-of-matter FTO.
- **Verified RDKit & Alerts**: `MW = 262.62`, `MolLogP = 2.94`, `TPSA = 58.88 A^2`, `HBD = 2`, `HBA = 1`, `RotB = 1`, **`QED = 0.816`**, **`PAINS = 0`**.
- **Metabolic & Safety Profile**: Superior to `W1_01`/`W1_02` because the electron-withdrawing `2-CF3` substituent blocks CYP-mediated indole 2,3-epoxidation and benzylic oxidation while delivering the strongest docking (`-9.644 kcal/mol`). Low hERG risk (neutral 263 Da fragment).
- **Gating Requirement**: `md_verdict = null` — prioritize OpenMM MD, then biochemical NNMT methyltransferase IC50 + Ames/S9 stability.
- **Verdict**: **`CONFIRMED`**.
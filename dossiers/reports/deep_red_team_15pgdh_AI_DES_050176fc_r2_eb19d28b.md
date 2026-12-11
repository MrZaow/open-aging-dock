<!-- task_key=deep_red_team:15pgdh_AI_DES_050176fc:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `AI_DES_050176fc` (`BIARYL-CPA`)
- **Patent / FTO**: `0` ChEMBL analogs `>= 70%` Tanimoto — clean composition-of-matter FTO.
- **Verified RDKit & Alerts**: `MW = 309.37`, `MolLogP = 2.94`, `TPSA = 66.40 A^2`, `HBD = 2`, `HBA = 2`, `RotB = 5`, **`QED = 0.892`**, **`PAINS = 0`**.
- **PK & Tox Assessment**: Low MW (`309 Da`) + 1-aminocyclopropane-1-carboxylic acid (ACPC) sterically hinders acyl-glucuronide hydrolysis and blocks beta-oxidation; acidic headgroup minimizes hERG risk. Main gap: **`md_verdict = null`** (awaiting OpenMM MD stability check) plus standard `CYP2C9` / `UGT` screening.
- **Verdict**: **`CONFIRMED`** — high-QED (`0.892`), FTO-free `15pgdh` scaffold ready for OpenMM MD.
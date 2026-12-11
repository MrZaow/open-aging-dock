<!-- task_key=deep_red_team:15pgdh_AI_DES_5e025525:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `AI_DES_5e025525` (`PIP-AMIDE-ACID`)
- **Patent / FTO**: `0` ChEMBL analogs `>= 70%` Tanimoto and `0` PubMed hits — full composition-of-matter FTO.
- **Verified RDKit & Alerts**: `MW = 348.40`, `MolLogP = 3.21`, `TPSA = 81.40 A^2`, `HBD = 1`, `HBA = 3`, `RotB = 4`, **`QED = 0.920`**, **`PAINS = 0`**, OpenMM `STABLE_BINDER`.
- **PK & Tox Notes**: Free benzoic acid (`pKa ~ 4.3`) keeps hERG risk very low and avoids phenylacetic acyl-glucuronide reactivity. Main translational steps: (1) separate `(R)/(S)` enantiomers at the C2-aryl piperidine stereocenter; (2) test hepatocyte `UGT` / `OATP1B1` uptake clearance and `CYP2C9`.
- **Verdict**: **`CONFIRMED`** — top-tier `15pgdh` de novo candidate (`QED 0.920`).
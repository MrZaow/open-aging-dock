<!-- task_key=deep_red_team:cd38_CD38_W3_02:r2 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `CD38_W3_02`
- **Patent / FTO**: `0` ChEMBL analogs `>= 70%` Tanimoto and `0` PubMed hits — strong composition-of-matter FTO vs GSK/Mayo `78c` thiazoloquinazolinone patents.
- **Verified RDKit & Alerts**: `MW = 414.53`, `MolLogP = 3.74`, `TPSA = 89.13 A^2`, `HBD = 2`, `HBA = 7`, `RotB = 7`, `QED = 0.573`, **`PAINS = 0`**, OpenMM `STABLE_EXPLICIT`.
- **Selectivity & PK Liabilities**:
  1. **PARP1/PARP2 Off-Target Risk**: 4-substituted `phthalazin-1(2H)-ones` are the canonical NAD+-mimetic PARP1/2 pharmacophore (cf. olaparib); must counter-screen recombinant **PARP1/2 IC50**.
  2. **Thiazole & RotB**: Unsubstituted 2/4-thiazole rings can undergo CYP oxidative ring cleavage (check hepatocyte GSH trapping, Ames, and hERG; `RotB = 7` suggests rigidifying the `COCCO` methoxyethoxy tail).
- **Verdict**: **`CONFIRMED`** — FTO-clean `78c` scaffold-hop ready for synthesis and PARP1/2 + CD38 selectivity profiling.
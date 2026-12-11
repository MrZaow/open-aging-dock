<!-- task_key=deep_red_team:nlrp3_NLRP3_W3_12:r1 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 1 Deep Red-Team Audit — `NLRP3_W3_12`
- **FTO & Novelty**: `0` ChEMBL analogs >=70% Tanimoto and `0` PubMed hits — strong composition-of-matter FTO novelty.
- **Verified RDKit & Structural Alerts (ChEMBL Beaker)**: `MW = 353.38`, `MolLogP = 3.12`, `TPSA = 105.93 A^2`, `HBD = 2`, `HBA = 6`, `RotB = 3`, `QED = 0.749`, **`PAINS = 0`** (BMS/MLSMR azo filters are false matches on the tetrazole ring). OpenMM `STABLE_EXPLICIT`.
- **PK & Counter-Screen Priorities**:
  1. **2-Methylfuran CYP Bioactivation**: Disubstituted furan rings can undergo CYP-mediated ring oxidation to cis-enediones; run human/mouse liver microsome **GSH trapping** (and consider replacing the furan with a 3-methylisoxazole/pyrazole backup).
  2. **Permeability & Clearance**: Acidic tetrazole (`pKa ~ 4.5`) + `TPSA 105.9` may reduce passive Caco-2 permeability or engage OATP/UGT clearance; low hERG risk expected for an anionic tetrazole.
- **Verdict**: **`CONFIRMED`** — advance to synthesis (`synthesis_dossier`) and NLRP3 ATPase/IL-1beta IC50 + GSH stability check.
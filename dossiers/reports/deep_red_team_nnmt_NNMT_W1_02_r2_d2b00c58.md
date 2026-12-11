<!-- task_key=deep_red_team:nnmt_NNMT_W1_02:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Round 2 Deep Red-Team Audit — `NNMT_W1_02`
- **Patent / FTO**: `PubChem CID = 0`, `0` ChEMBL `>= 70%` analogs — open FTO.
- **Verified RDKit & Alerts**: `MW = 224.65`, `MolLogP = 1.41`, `TPSA = 79.11 A^2`, `HBD = 3`, `HBA = 2`, `RotB = 2`, `QED = 0.721`, `PAINS = 0`.
- **Medicinal Chemistry Liability**: `2-(hydroxymethyl)-1H-indole` (`c1(CO)[nH]...`) can undergo protonation or SULT sulfation followed by elimination of water/sulfate to generate a reactive **aza-ortho-quinone methide / 2-methyleneindoleninium** electrophile (DNA/GSH adduct & Ames alert), alongside rapid primary alcohol UGT/ADH clearance. `md_verdict` is also `null`.
- **Verdict**: **`DOWNGRADE_RISK`** — deprioritize behind `2-CF3` analog `NNMT_W1_08` unless OpenMM MD passes and Ames/S9+GSH trapping is clean.
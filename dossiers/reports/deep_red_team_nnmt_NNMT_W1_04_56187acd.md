<!-- task_key=deep_red_team:nnmt_NNMT_W1_04 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nnmt_NNMT_W1_04`
- **Novelty, FTO & Structural Fit**: `COc1ccc2c(C(=O)N)c(C)[nH]c2c1` (`5-methoxy-2-methyl-1H-indole-3-carboxamide`) has `CID = 0` and **zero ChEMBL neighbors at >=70% Tanimoto**. Docks at `-8.736 kcal/mol` contacting `ASP167_A`, `ASP197_A`, `SER201_A`, `SER213_A`, `TYR203_A`, and `TYR204_A`.
- **DMPK Watchouts**: Electron-donating `5-OMe` lowers oxidative stability vs `6-Cl` (`NNMT_W1_01`) or `2-CF3` (`NNMT_W1_08`) and risks `O`-demethylation to toxic `5-hydroxyindole` quinone-imine -> monitor `5-OCF3` or `5-OCHF2` metabolically blocked backups and run OpenMM GPU MD (`md = null`).
- **Conclusion (`CONFIRMED`)**: Clean polar de novo analog; evaluate GPU MD + `NNMT IC50`.
<!-- task_key=deep_red_team:nnmt_NNMT_W1_02 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nnmt_NNMT_W1_02`
- **Novelty, FTO & Structural Rationale**: `NC(=O)c1c(CO)[nH]c2cc(Cl)ccc12` has **`CID = 0` and zero ChEMBL neighbors >=70% Tanimoto**. Swapping `2-CF3` (`NNMT_W1_08`) for `2-CH2OH` boosts aqueous solubility, reduces `cLogP` (~1.2 vs 2.8), and adds an H-bond donor/acceptor vector targeting `ASP197_A`/`SER201_A` in the active site (`-9.397 kcal/mol`).
- **Chemical Stability Watchout**: Electron-rich `2-(hydroxymethyl)indole` can undergo acid-catalyzed dehydration to reactive **azafulvene / quinone-methide-like `3-methyleneindoleninium`** species if strongly activated — compare directly against **7-azaindole** or **`2-(methoxymethyl)` (`-CH2OMe`) / `2-CF3` (`NNMT_W1_08`)** backups alongside OpenMM GPU MD (`md = null`).
- **Conclusion (`CONFIRMED`)**: Clean polar de novo analog; advance to MD & `MTase-Glo IC50`.
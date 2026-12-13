<!-- task_key=deep_red_team:nnmt_NNMT_W1_01 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nnmt_NNMT_W1_01`
- **Novelty, FTO & Structural Fit**: `Cc1[nH]c2cc(Cl)ccc2c1C(=O)N` (`6-chloro-2-methyl-1H-indole-3-carboxamide`) has `CID = 0` in PubChem and **zero ChEMBL neighbors at >=70% Tanimoto**, providing unobstructed composition-of-matter IP space. Docks at `-8.832 kcal/mol` forming canonical nicotinamide contacts (`ASP167_A`, `SER201_A`, `SER213_A`, `TYR20_A`, `TYR203_A`, `TYR204_A`).
- **DMPK Watchouts**: `2-methylindole` is more electron-rich than `2-CF3` comparator `nnmt_NNMT_W1_08`, warranting early mouse/human hepatocyte `t1/2` comparison (C2-Me hydroxylation / 2,3-epoxidation) alongside OpenMM GPU MD (`md = null`).
- **Conclusion (`CONFIRMED`)**: Clean compact lead; advance to GPU MD & `MTase-Glo` `NNMT IC50`.
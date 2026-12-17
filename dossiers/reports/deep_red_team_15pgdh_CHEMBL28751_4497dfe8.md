<!-- task_key=deep_red_team:15pgdh_CHEMBL28751 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL28751`
- **FTO & Scaffold Read-Across**: Legacy endothelin discovery matter (`CID 10383833`, `BDBM50034412`, close regioisomer `CHEMBL433234 93.3%`, `283175`/`25977 67.3%`) is inactive at its primary historical target (**`ET-1R IC50 = 42,000 nM`**).
- **Safety & PK Check**: `ALogP = 3.20`, peripheral `PSA = 101.30 A^2`, `Ro5 = 0`, `0` structural alerts (`9PFM` `1.368 A` MD, `-10.367 kcal/mol`). Watch for in vivo `N`-deacetylation to free amine `CHEMBL281427` (`68.0%`).
- **Verdict (`CONFIRMED`)**: Advance to synthesis/procurement & `15-PGDH` + `COX-1/2` / `Ames` confirmation.
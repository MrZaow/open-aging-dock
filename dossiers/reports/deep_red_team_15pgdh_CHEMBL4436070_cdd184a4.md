<!-- task_key=deep_red_team:15pgdh_CHEMBL4436070 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL4436070`
- **Patent / FTO & Availability**: Live ChEMBL `>=70%` search yields **`0` hits** (`nearest: CHEMBL2289612 63.5%`, `CHEMBL1325295 62.5%`), while `PubChem CID 2324749` links directly to screening catalog IDs (`Z56794576`, `AKOS034455656`, `BDBM50522893`).
- **Selectivity & PK Fit**: `ALogP = 3.14`, peripheral `PSA = 105.98 A^2` (`9PFM` `1.746 A` MD, `-10.851 kcal/mol`, `Ro5 = 0`, `0` alerts), only weak `Mcl-1 IC50 = 19 uM`. Monitor `N-(1,2,4-triazol-4-yl)` acyl-aminotriazole hydrolysis in S9.
- **Verdict (`CONFIRMED`)**: Ready for catalog procurement & recombinant `15-PGDH IC50` testing.
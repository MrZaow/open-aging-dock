<!-- task_key=deep_red_team:15pgdh_CHEMBL113346 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL113346`
- **FTO & Scaffold Optimization Path**: Live ChEMBL `>=70%` search returns **`0` matches** (`nearest: benzimidazolone CHEMBL4284084 63.3%`, isomeric isoxazole `CHEMBL27135 62.2%`; `CID 44340725`).
- **Safety Profile**: Clean `ALogP = 2.72`, `PSA = 98.22 A^2`, `Ro5 = 0`, `0` alerts, `9PFL` `1.437 A` MD, `A10 ET-1 > 32 uM`. Plan standard mini-`Ames` (`TA98/TA100 +/- S9`) for the free `4-NH2` aniline & compare `4-NHAc` / benzimidazolone `CHEMBL4284084` masks in SAR.
- **Verdict (`CONFIRMED`)**: Advance to 1-step synthesis & `15-PGDH` + `Ames` profiling.
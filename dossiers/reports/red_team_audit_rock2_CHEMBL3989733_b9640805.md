<!-- task_key=red_team_audit:rock2_CHEMBL3989733 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL3989733` (`OMILOXETINE`)
- **MD, Ro5 & Structural Alert**: `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.957 A`, `100%` persistence, `-10.633 kcal/mol`, `MM-int = -46.22 kcal/mol`), **but** ChEMBL (`CHEMBL3989733`, `CID 9981949`, `oral=False`, `bbw=0`) flags **`Ro5 = 1`** (**`ALogP = 5.06 > 5`**, `MW = 465.50`), low **`PSA = 48.00 A^2`** (`HBD = 0`), **`QED = 0.4567`**, and **`Ketone[MLSMR]`** on its phenacylpiperidine core.
- **Data Gap & Lipophilic Amine Risk**: `0` `>=70%` ChEMBL analogs, `0` direct bioactivities, `0` `hERG` (`CHEMBL240`), `0` `ROCK2` (`CHEMBL2973`) records (abandoned SSRI scaffold combining tertiary amine + `ALogP > 5`).
- **Verdict (`DOWNGRADE_RISK`)**: `Ro5 = 1` (`ALogP 5.06`), low `PSA 48.00 A^2`, `Ketone[MLSMR]` alert, and zero `ROCK2`/`hERG` evidence.
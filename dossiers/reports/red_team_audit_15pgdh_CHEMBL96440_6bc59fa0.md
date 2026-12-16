<!-- task_key=red_team_audit:15pgdh_CHEMBL96440 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL96440`
- **Verified Immunosuppressant Catch**: Despite `0.968 A` MD and `QED = 0.7978` (`ALogP 3.88`, `PSA 46.92 A^2`), live ChEMBL uncovers **`rat mixed leukocyte response (MLR) immunosuppressant IC50 = 110.0 nM`** and **`human HMLR IC50 = 1,100.0 nM`** (`4` analogs `CHEMBL329134` `82.2%`, `1541915` `81.4%`, `96621` `71.1%`, `1388292` `70.2%`; `CID 33954335`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar T-cell/immune suppression contraindicated for tissue regeneration `15-PGDH` therapy.
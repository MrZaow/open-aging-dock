<!-- task_key=red_team_audit:15pgdh_CHEMBL16303 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL16303` (`15pgdh_CHEMBL16303`)
- **Selectivity & Permeability Audit**: Live ChEMBL confirms **`Glutamate AMPA receptor IC50 = 3,200 nM`** (`NMDA 98–100 uM`; `1` analog `CHEMBL280498` `77.8%`), paired with moderate MD drift (`2.803 A` RMSD). Furthermore, a **zwitterionic secondary-amine + `-COOH` + acidic tetrazole** (`ALogP 1.81`) faces low passive transcellular permeability (`PAMPA`/`Caco-2`) to reach intracellular `15-PGDH`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Require both cell-free AND cellular `PGE2`-accumulation `EC50` in intact hepatocytes/`A549` cells plus `GRIA` (`AMPA`) counter-screen.
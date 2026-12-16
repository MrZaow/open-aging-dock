<!-- task_key=red_team_audit:nlrp3_CHEMBL19929 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL19929`
- **Dual CNS & Warhead Liability**: Live ChEMBL reports **`NMDA (Grin1/Grin2b) IC50 = 1,000 nM`** alongside a **`Dundee:triple bond`** reactive alkyne alert (`ALogP = 4.49`, `TPSA = 52.15 A^2`, `CHEMBL417822` `70.3%` similarity) and near-threshold `2.815 A` MD (`QED = 0.647`).
- **Verdict (`DOWNGRADE_RISK`)**: Micromolar CNS `NMDA` blockade plus mechanism-based CYP-inactivating alkyne liability.
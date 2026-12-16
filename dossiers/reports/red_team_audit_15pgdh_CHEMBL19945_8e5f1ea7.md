<!-- task_key=red_team_audit:15pgdh_CHEMBL19945 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL19945`
- **Potent CNS NMDA Off-Target**: Despite `-11.470 kcal/mol` consensus docking and `0.866 A` MD RMSD (`ALogP 4.10`, `PSA 52.15 A^2`), live ChEMBL confirms **`Glutamate NMDA receptor (Grin1/Grin2b) IC50 = 481.0 nM`** alongside series analogs `CHEMBL19506` (`82.8%`) and `CHEMBL19636` (`70.3%`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-500 nM excitotoxic/psychotomimetic `NMDA` receptor off-target liability.
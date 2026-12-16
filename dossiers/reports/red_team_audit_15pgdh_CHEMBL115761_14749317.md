<!-- task_key=red_team_audit:15pgdh_CHEMBL115761 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL115761`
- **Sub-500 nM NMDA Blockade**: Outperforms only in docking (`-11.015 kcal/mol`, `1.192 A`), **but** live ChEMBL confirms **`Glutamate receptor ionotropic NMDA 1 IC50 = 420.0 nM`** (`CHEMBL114536` `81.5%`, brain-penetrant `PSA 44.81 A^2`, `ALogP 3.26`).
- **Verdict (`DOWNGRADE_RISK`)**: CNS `NMDA` inhibition liability (`420 nM`).
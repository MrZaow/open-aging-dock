<!-- task_key=red_team_audit:15pgdh_CHEMBL19929 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL19929`
- **Structural Warhead & CNS Liability**: Despite top consensus docking (`-11.502 kcal/mol`, `1.438 A` MD), live ChEMBL links `CHEMBL19929` (`CID 44272910`, `CHEMBL417822` `70.3%`) to **`NMDA NR1A/2B` (`[3H]ifenprodil`, `IC50 > 1 uM`) in an in vivo `6-OHDA` Parkinsonian series**, while embedding an internal alkyne (`C#Cc1ccc2...`) prone to `CYP` mechanism-based inactivation.
- **Verdict (`DOWNGRADE_RISK`)**: CNS piperidine-alkyne reactive and `NR2B` class liabilities.
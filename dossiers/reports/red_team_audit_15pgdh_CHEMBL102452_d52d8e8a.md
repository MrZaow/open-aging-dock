<!-- task_key=red_team_audit:15pgdh_CHEMBL102452 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL102452`
- **CNS Histamine H3R Liability Check**: Attractive drug-likeness (`QED = 0.8218`, `ALogP = 3.42`, `PSA = 62.28 A^2`, `Ro5 = 0`, `0` alerts, `1.016 A` MD), **however** live ChEMBL flags **`Histamine H3R Ki = 128.82 nM`** (`H1R = 3.55 uM`, `H2R = 33.9 uM`; `CHEMBL105267` `85.7%`, `323562` `76.7%`, `102416` `76.7%`, `25688` `73.2%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify recombinant `15-PGDH` `IC50` vs `H3R` wakefulness/sleep antagonism (`>100x` margin required).
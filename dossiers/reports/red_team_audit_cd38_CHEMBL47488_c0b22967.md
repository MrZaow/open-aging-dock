<!-- task_key=red_team_audit:cd38_CHEMBL47488 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL47488`
- **Opioid CNS Liability**: Parent basic tertiary-amine morphinanone (`ALogP 5.44`, `TPSA 40.54 A^2`, `1` neighbor `CHEMBL48390` `70.0%`) binds **`KOR Ki = 780 nM`**, **`MOR Ki = 2,200 nM`**, and `DOR` (`10,000 nM`, `CHEMBL1148293`). Neutral N-acyl quinolone `cd38_AI_DES_a1b5f4dd` already eliminates this basic amine.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar opioid CNS exposure superseded by N-acyl AI analog.
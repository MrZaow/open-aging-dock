<!-- task_key=red_team_audit:cd38_CHEMBL4303797 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL4303797`
- **Physicochemical & Series Profile**: Zero alerts, zero Ro5 violations (`MW 430.92`, `ALogP 2.97`, `TPSA 84.30 A^2`, `QED 0.689`), docking at `-10.896 kcal/mol` (`-30.91 kcal/mol` MD, `2.295 A` RMSD). Live ChEMBL flags duplicate `CHEMBL2282213` (`100%`) and `3` analogs (`CHEMBL2282222` `85.7%`, `2282214` `82.8%`, `2282219` `80%`) with `9.9–22.4 uM` `HIV-1` & `38.7–100 uM` cytotoxicity (`PMID 25701249`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CD38` `IC50` alongside HepG2/PBMC viability & `hERG`.
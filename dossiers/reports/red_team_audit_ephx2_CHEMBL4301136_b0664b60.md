<!-- task_key=red_team_audit:ephx2_CHEMBL4301136 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ephx2_CHEMBL4301136`
- **High-PSA Validation Gap**: Clean `ALogP = 3.02`, `Ro5 = 0`, `0` alerts, strong docking `-11.621 kcal/mol` (`CHEMBL4175341` `100%`, `4300178`/`4170849` `83.9%`), **but** lacks ChEMBL bioactivity, OpenMM MD (`mv = None`), & faces high `PSA = 119.94 A^2` permeability risk.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD, cell-free `sEH` (`EPHX2`) `IC50`, & `PAMPA`.
<!-- task_key=red_team_audit:nlrp3_CHEMBL117309 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL117309`
- **Kinase Hinge Promiscuity Risk**: Although `1.379 A` stable in MD (`ALogP 3.13`, `TPSA 86.88`), the `2-anilino-quinazolinedione` core is a classic ATP-hinge kinase motif (`Lck IC50 = 11 uM`; cousins `CHEMBL114963` `78%`, `330903` `76.5%`, `324506` `75%` hit `Lck` at `460–770 nM`) plus cyclic imide `BRENK` alert.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run cell-free `NLRP3` ATPase `IC50` alongside a broad kinome selectivity panel & `pH 7.4` hydrolysis.
<!-- task_key=red_team_audit:cd38_CHEMBL117309 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL117309`
- **Kinase & Hydrolytic Alert**: Clean polarity (`MW 356.33`, `ALogP 3.13`, `TPSA 86.88 A^2`), **still** shows `Lck IC50 = 11,000 nM` (`CHEMBL1135526`) within a `460–770 nM` `Lck` series (`CHEMBL114963` `78.0%`, `330903` `76.5%`, `324506` `75.0%`), weaker MD than `CHEMBL114671` (`1.921 A` vs `1.220 A`), and a cyclic dimethylimide `BRENK` alert.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run human `CD38` `IC50` + `LCK` panel & `pH 7.4` imide stability.
<!-- task_key=deep_red_team:15pgdh_CHEMBL17818 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_CHEMBL17818` (`CID 13912279`)
- **Close-Analog & Physicochemical Edge (`CHEMBL1124479`)**: `N-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide` holds the tightest OpenMM trajectory RMSD among catalog 15-PGDH hits (**`RMSD = 1.044 A`**, `-28.93 kcal/mol`, `SER138_A`/`NAD302_A`/`GLN148_A`). Swapping the acidic `-SO2CF3` (`CHEMBL277748`, `ALogP 4.68`) to neutral **`-SO2Et` (`pKa ~10`) eliminates mitochondrial protonophore uncoupling risk**, keeps `CysLT` weak (`42%` single-point only), and achieves superior `QED` (`0.73`, `ALogP 4.18`) over bicyclic neighbor `CHEMBL428514` (`79.5%`, `ALogP 5.33`, `QED 0.48`).
- **ADME Focus**: Check `2-naphthylmethyl` benzylic ether oxidation and `N->C` quinoline swap (`CHEMBL17809`-hybrid) to lower `ALogP` <3.5.
- **Conclusion (`CONFIRMED`)**: Elite `1.044 A` MD core ready for `15-PGDH IC50`.
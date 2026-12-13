<!-- task_key=red_team_audit:maob_CHEMBL116820 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL116820` (`maob_CHEMBL116820`)
- **SAR & CNS Profile**: Superior reversible bis-amide (`QED 0.746`, `PSA 58.6`, `10x` attenuated `Vasopressin V2 IC50 = 4,100 nM`, `V1a = 7,700 nM`; `2` neighbors `CHEMBL332060` `88%`, `CHEMBL333135` `70.9%`), `-12.178 kcal/mol` in the `MAO-B` aromatic cage.
- **Gap**: Lacks OpenMM MD (**`md_verdict = None`**) and experimental reversible `MAO-B` vs `MAO-A` `IC50`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run OpenMM MD stability check, then test human `MAO-B`/`MAO-A` `IC50` alongside `AVPR2` selectivity verification (`<100 nM` `MAO-B` goal).
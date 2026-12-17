<!-- task_key=red_team_audit:hsd11b1_CHEMBL112039 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `hsd11b1_CHEMBL112039`
- **Solubility, Dynamic & Specificity Checks**: Clean `CYP17A1 IC50 > 30,000 nM` (`3` analogs `71.7%`), **but** violates `Ro5 = 1` (**`ALogP = 5.25`**, `PSA = 41.79 A^2`) and lacks `11beta-HSD1` OpenMM MD (`mv = None`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` MD, kinetic solubility, & `11beta-HSD1` vs `11beta-HSD2` `IC50`.
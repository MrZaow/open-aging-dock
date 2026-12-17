<!-- task_key=red_team_audit:ephx2_CHEMBL96711 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ephx2_CHEMBL96711`
- **FTO & Safety Margin vs Validation Gap**: `Ro5 = 0` (`ALogP 3.31`, `PSA 96.03 A^2`, `0` alerts, `0` close ChEMBL analogs, `-11.263 kcal/mol` score) with no toxic hits (`Unchecked -7% to 36%`), **but** `md_verdict = None`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD on `EPHX2` & measure recombinant `sEH` (`PHOME`) `IC50`.
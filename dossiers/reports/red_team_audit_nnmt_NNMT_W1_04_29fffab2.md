<!-- task_key=red_team_audit:nnmt_NNMT_W1_04 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `NNMT_W1_04` (`nnmt_NNMT_W1_04`)
- **Red-Team Comparison**: `0` ChEMBL `>=70%` hits (`QED = 0.779`), **however** scores weakest in the W1 series (`-8.736 kcal/mol` vs `-9.644` for `NNMT_W1_08`), lacks OpenMM MD stability (**`md_verdict = None`**), and substitutes the blocked `5-Cl` atom with a metabolically labile **`5-methoxy`** group (susceptible to CYP2D6/1A2 O-demethylation to reactive 5-hydroxyindole).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Require OpenMM MD (`+SAH`), hepatocyte `CLint` check, and `NNMT` `IC50` before advancing over `5-Cl`/`2-CF3` sibling `NNMT_W1_08`.
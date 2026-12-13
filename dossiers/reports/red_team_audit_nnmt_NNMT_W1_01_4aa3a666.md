<!-- task_key=red_team_audit:nnmt_NNMT_W1_01 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `NNMT_W1_01` (`nnmt_NNMT_W1_01`)
- **Design & Kinetic Gap**: Live ChEMBL `>=70%` similarity returns **`0` hits** (`QED = 0.742`, `0` PAINS/Brenk), stripping the `2-COOH` NMDA moiety. However, **`md_verdict = None`** and small fragment footprint (`-8.832 kcal/mol` on `NNMT` `9GVW`/`9GVM` + `SAH`) suggest fast off-rate / micromolar IC50 without a cofactor-pocket tail.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run OpenMM explicit-water MD (`+SAH`) and benchmark `NNMT` MTase-Glo `IC50` alongside `NNMT_W1_08` (`2-CF3` `-9.644 kcal/mol`).
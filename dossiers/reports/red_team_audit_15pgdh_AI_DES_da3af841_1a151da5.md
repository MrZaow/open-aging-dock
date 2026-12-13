<!-- task_key=red_team_audit:15pgdh_AI_DES_da3af841 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `DESNAPHTYL-AMIDE-ACID` (`15pgdh_AI_DES_da3af841`)
- **Chemical Profile**: Live ChEMBL `>=70%` search returns **`0` hits** (`QED = 0.856`, `-9.756 kcal/mol` on `NAD302_A`), cleanly substituting the naphthyl core with a `meta-CF3`-phenyl piperidine terephthalamide acid (non-basic aniline nitrogen, peripheral `-COOH` blocking BBB entry).
- **Verification Gap**: Currently **`md_verdict = None`** and scores `-9.756 kcal/mol` (weaker than `PIP-AMIDE-ACID` `-10.959` and `AI_PERI_07` `-10.641`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Queue OpenMM explicit-solvent MD first to confirm pose persistence (`<2.5 A` RMSD) before advancing to `15-PGDH` assay.
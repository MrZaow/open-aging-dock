<!-- task_key=red_team_audit:15pgdh_AI_DES_6a036148 | type=red_team_audit | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `PYRAZOLE-INDOLINE-CF3` (`15pgdh_AI_DES_6a036148`)
- **Design & Stability Audit**: Live ChEMBL `>=70%` similarity returns **`0` hits** (`QED 0.682`, `-10.418 kcal/mol`, `6` polar pocket contacts), OpenMM `STABLE_BINDER` (`RMSD = 2.017 A`, `-33.8 kcal/mol` binding energy). Neutral N-acyl indoline + peripheral pyrazole-carboxylic acid eliminates basic-amine NMDA/hERG risks and restricts CNS BBB penetration.
- **Verdict (`CONFIRMED`)**: Synthesize behind `AI_PERI_07`/`PIP-AMIDE-ACID` and test recombinant `15-PGDH` `IC50`, `COX-1/2`, and `hERG`.
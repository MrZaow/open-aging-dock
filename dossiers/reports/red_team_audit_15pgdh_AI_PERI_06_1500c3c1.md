<!-- task_key=red_team_audit:15pgdh_AI_PERI_06 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `AI_PERI_06` (`15pgdh_AI_PERI_06`)
- **Head-to-Head Deficit**: Although free of ChEMBL `>=70%` analogs and basic NR2B amines, `AI_PERI_06` underperforms its `para-CONH2` twin `AI_PERI_07` on four metrics: weaker Vina score (`-10.121` vs `-10.641 kcal/mol`), higher conformational spread (`0.454` vs `0.008 kcal/mol`), looser MD trajectory (`2.813 A` vs `1.984 A` RMSD), and `0` `NAD` cofactor interactions.
- **Verdict (`DOWNGRADE_RISK`)**: Synthesize only as a carboxylic acid comparator paired with `AI_PERI_07`, never as standalone priority.
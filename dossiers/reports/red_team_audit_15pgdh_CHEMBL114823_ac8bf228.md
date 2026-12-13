<!-- task_key=red_team_audit:15pgdh_CHEMBL114823 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL114823` (`15pgdh_CHEMBL114823`)
- **Red-Team Audit**: Live ChEMBL returns **`NMDA 1 IC50 = 320 nM`** with `3` close analogs (`CHEMBL116224` `81.8%`, `CHEMBL324940` `72.1%`, `CHEMBL113936` `70%`), driven by the un-acylated basic tertiary piperidine pharmacophore, plus an **internal propargyl-like alkyne (`-C#C-CH2-`)** (`CNS`/CYP-inhibition risk) despite crisp `1.574 A` MD stability (`100%` persistence).
- **Portfolio Comparison**: Neutral AI de novo carboxamide `AI_PERI_07` (`1.984 A` RMSD) removes both the basic tertiary amine and the alkyne.
- **Verdict (`DOWNGRADE_RISK`)**: Deprioritize behind alkyne-free/non-basic AI designs unless `NMDA1`/`GluN2B` SAR shows `>100x` separation.
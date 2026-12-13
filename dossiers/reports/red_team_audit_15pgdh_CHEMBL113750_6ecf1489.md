<!-- task_key=red_team_audit:15pgdh_CHEMBL113750 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL113750` (`15pgdh_CHEMBL113750`)
- **Red-Team Flags**: Although `NMDA 1` potency drops to `15,000 nM` (`15 uM`) with tight MD stability (`RMSD 1.975 A`, `100%` persistence), the molecule sits in the `NMDA` pharmacophore series (`CHEMBL114514` `80.8%`, `CHEMBL114644` `70.9%`) and carries both a **terminal aryl alkyne (`-C#C-`)** (mechanism-based CYP inactivation risk) and a **basic tertiary piperidine**.
- **Portfolio Comparison**: Alkyne-free neutral AI carboxamide `AI_PERI_07` (`1.984 A` RMSD) cleanly eliminates both alerts.
- **Verdict (`DOWNGRADE_RISK`)**: Deprioritize behind alkyne-free neutral AI scaffolds unless terminal alkyne is removed.
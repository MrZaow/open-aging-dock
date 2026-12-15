<!-- task_key=red_team_audit:cd38_CHEMBL96138 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL96138`
- **Stability & Pocket Defect**: Despite `1.127 A` MD RMSD and weak `C3aR IC50 = 32,000 nM` (`CHEMBL1133826`), the molecule embeds a hydrolytically labile **`Dundee:imine` (`C=N-CH2-Ar`)** Schiff base on an oxidizable `4-acetamido-di-N-benzyl` core (`ALogP 4.76`, `0` ChEMBL `>=70%` cousins) and fails to form canonical `ASP155`/`GLU226` `CD38` active-site H-bonds.
- **Verdict (`DOWNGRADE_RISK`)**: Exocyclic imine instability and lack of `ASP155`/`GLU226` engagement.
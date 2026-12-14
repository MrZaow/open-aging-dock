<!-- task_key=red_team_audit:cd38_BROAD_02129 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `HTH-01-015` (`cd38_BROAD_02129`)
- **On-Target & Toxicity Barrier**: Although achieving `1.260 A` MD RMSD (`-11.106 kcal/mol`), `HTH-01-015` (`CHEMBL4303250`, `2` close analogs `CHEMBL5202161` `82.5%`, `5190521` `77.3%`, low `QED = 0.467`) is a `100 nM` `NUAK1` AMPK-related kinase inhibitor (`PMID 24171924`) with **`CYP2C9 IC50 = 1.07 uM`** DDI alert and `qHTS` cytotoxicity flags (`AID 1296008`).
- **Verdict (`DOWNGRADE_RISK`)**: Rank well behind clean `CD38_W3_02` and `CHEMBL59397` due to 100 nM NUAK1 inhibition and CYP2C9/cytotoxicity flags.
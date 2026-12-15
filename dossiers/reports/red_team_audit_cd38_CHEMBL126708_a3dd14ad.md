<!-- task_key=red_team_audit:cd38_CHEMBL126708 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL126708`
- **Pharmacological & Pose Deficit**: Lipophilic (`ALogP 5.17`, `MW 475.65`, `1` Ro5 violation, `1` neighbor `CHEMBL125748` `79.7%`), inhibits **`Vasopressin receptor` (`IC50 = 790 nM`, `CHEMBL1125325`)** and `Oxytocin` (`8,500 nM`), and fails to engage key `CD38` `Trp125`/`Trp189`/`Glu226` residues. Directly superseded by `PROMISING_NOVEL` sibling `cd38_CHEMBL125343` (`AVP 100 uM`, `OT 10 uM`).
- **Verdict (`DOWNGRADE_RISK`)**: Off-target `790 nM` `AVPR` block and `Ro5=1` lipophilicity.
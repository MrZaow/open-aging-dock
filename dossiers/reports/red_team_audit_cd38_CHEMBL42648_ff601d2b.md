<!-- task_key=red_team_audit:cd38_CHEMBL42648 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL42648`
- **Mammalian Safety Gap**: Clean PAINS (`0`) and `QED = 0.762`, **however** `4` close ChEMBL records (`CHEMBL2114941` `100%`, `264055` `83.6%`, `296872` `83.3%`) reflect `96–100%` antiparasitic anthelmintic activity (`benzoyl-acylurea` scaffolds often cause tubulin/mitochondrial tox) alongside `2.873 A` MD drift.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `CD38` `IC50`, HepG2 viability (`CC50`), & `hERG`.
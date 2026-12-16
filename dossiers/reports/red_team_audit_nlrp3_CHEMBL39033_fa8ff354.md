<!-- task_key=red_team_audit:nlrp3_CHEMBL39033 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL39033`
- **Antiproliferative Cytotoxicity Catch**: Live ChEMBL confirms **`A549 human lung IC50 = 440 nM`** and **`SK-OV-3 human ovarian IC50 = 560 nM`** (`K562 = 4,120 nM`) across `3` close analogs (`CHEMBL1806699` `89.1%`, `186524`/`361244` `87.7%`). Cellular cytokine assays would falsely conflate cytostasis/apoptosis with `NLRP3` inhibition.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-500 nM human epithelial cytotoxicity.
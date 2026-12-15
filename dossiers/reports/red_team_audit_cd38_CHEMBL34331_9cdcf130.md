<!-- task_key=red_team_audit:cd38_CHEMBL34331 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL34331`
- **Toxicity & MedChem Red Flags**: High lipophilicity (`ALogP 5.79`), racemic prenylflavanone (`CHEMBL590635` `100%`, `2` analogs `~72.5%`) with `3` structural alerts, **`NON-PROTEIN TARGET IC50 = 0.7 ug/mL`** (`78.1%` inhibition `CHEMBL1131718`), `osteoclast CC50 16.8 ug/mL` (`PMID 10360751`), and stereoisomer `PTP1B 5 uM`.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-ug/mL cellular assay activity and high lipophilicity disqualify as clean lead.
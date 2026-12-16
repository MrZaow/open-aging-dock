<!-- task_key=red_team_audit:nlrp3_CHEMBL61952 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL61952`
- **Sub-Micromolar Dual Eicosanoid Toxicity**: Even with `1.325 A` MD RMSD, live ChEMBL confirms **`Cyclooxygenase IC50 = 500 nM`** and **`5-LOX IC50 = 600 nM`** (`3` analogs `CHEMBL62336` `83%`, `62572` `80%`, `293617` `75.5%`), alongside `ALogP 4.33` and beta-ketoamide alerts—far worse GI/renal COX risk than `CHEMBL60165` (`6.2/20 uM`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar dual `COX`/`5-LOX` inhibition.
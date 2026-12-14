<!-- task_key=red_team_audit:nlrp3_BROAD_02380 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `KB-SRC-4` (`nlrp3_BROAD_02380`)
- **Cytotoxicity & Drug-Likeness Disqualification**: Although docking hits `-11.012 kcal/mol` (`1.404 A` MD `STABLE_BINDER`), live ChEMBL confirms **`CHEMBL2408776`** (`2` analogs `CHEMBL6192561` `93.4%`, `2408782` `70.9%`) exhibits equal growth arrest in normal **`HMEC` human mammary epithelial cells (`GI50 = 4,300 nM`)** and `SK-BR-3` (`4,800 nM`, **`RatioGI50 = 0.9`**), alongside `44 nM` `LCK` inhibition and poor **`QED = 0.246`**.
- **Verdict (`DOWNGRADE_RISK`)**: Unselective cytotoxicity and poor QED preclude further progression on `NLRP3`.
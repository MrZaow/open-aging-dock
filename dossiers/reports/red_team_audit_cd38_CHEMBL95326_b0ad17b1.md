<!-- task_key=red_team_audit:cd38_CHEMBL95326 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL95326`
- **Physicochemical & Cytotoxicity Flags**: Despite `1.209 A` MD stability, `ALogP = 5.22` paired with ultra-low **`TPSA = 15.27 A^2`** and a tertiary-secondary amine polycycle drives extreme CNS accumulation (`hERG`/phospholipidosis risk) and `13,000–20,000 nM` `LC50` across human glioma lines (`T98G`, `D283 Med`, `A172` `CHEMBL1131267`; `4` analogs `70.7–74.5%`).
- **Verdict (`DOWNGRADE_RISK`)**: Extreme lipophilicity, `15.3 A^2` TPSA, and glioma cytotoxicity.
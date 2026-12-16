<!-- task_key=red_team_audit:nlrp3_CHEMBL62061 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL62061`
- **Alerts & Eicosanoid Confounder**: Carries `ALogP 4.64`, `Dundee:beta-keto/anhydride` and `MLSMR:Dye 11` alerts, and `3` close analogs (`CHEMBL62772` `84.0%`, `64399` `83.3%`, `292884` `80.4%`) inhibiting **`COX` (`0.2–5.7 uM`) & `5-LOX` (`0.1–2.8 uM`, `PMID 2113951`)**, confounding cellular `IL-1beta` via leukotriene/prostaglandin suppression.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar COX/5-LOX series risk & alerts.
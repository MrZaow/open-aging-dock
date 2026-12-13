<!-- task_key=red_team_audit:hsd11b1_BROAD_00373 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — Anecortave-Acetate (`hsd11b1_BROAD_00373`)
- **Safety & Formulation Audit**: `CHEMBL4781942` / `CHEMBL2106613` (`QED 0.595`, `-10.91 kcal/mol`) shows clean `hERG AC50 = 30,000 nM`, **however `oral: False`**: formulated exclusively as an insoluble sub-Tenon/juxtascleral ophthalmic depot (`PMID 16217191`) whose C21 acetate ester rapidly hydrolyzes to `anecortave`.
- **Analog Activity**: Both `CHEMBL2106613` (`51.5%` GR activity, `EC50 = 212 nM`) and `77.6%`-similar analog `CHEMBL2348782` (`49.2%` GR activity, `EC50 = 62.9 nM`) show residual glucocorticoid-receptor modulation in ChEMBL without `11beta-HSD1` confirmation.
- **Verdict (`DOWNGRADE_RISK`)**: Non-oral ophthalmic depot PK and residual GR signaling preclude systemic repurposing.
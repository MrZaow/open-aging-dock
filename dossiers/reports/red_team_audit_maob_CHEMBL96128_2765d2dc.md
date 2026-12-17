<!-- task_key=red_team_audit:maob_CHEMBL96128 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_CHEMBL96128`
- **Dual Human Immune & Solubility Catch**: Live ChEMBL confirms **`rat MLR IC50 = 270.0 nM`**, **`Homo sapiens HMLR IC50 = 850.0 nM`**, and measured **`aqueous solubility = 0.4 ug/mL`** (`3` analogs `81.2–84.8%`) without `MD` stabilization (`mv = None`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-micromolar human immune suppression plus `0.4 ug/mL` extreme insolubility.
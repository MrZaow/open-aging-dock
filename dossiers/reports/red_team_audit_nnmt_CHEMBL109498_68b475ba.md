<!-- task_key=red_team_audit:nnmt_CHEMBL109498 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL109498`
- **Potent CNS H3R Off-Target Catch**: Despite `QED = 0.8159`, live ChEMBL confirms **`Histamine H3 receptor Ki = 38.0 nM`** with in vivo **`mouse ED50 = 6.5 mg/kg`** (`PSA = 28.68 A^2`, `CHEMBL113737` `70.5%`) and zero MD (`mv = None`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-50 nM CNS `H3R` wakefulness receptor off-target.
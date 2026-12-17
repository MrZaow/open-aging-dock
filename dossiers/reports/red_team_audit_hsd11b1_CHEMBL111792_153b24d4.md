<!-- task_key=red_team_audit:hsd11b1_CHEMBL111792 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `hsd11b1_CHEMBL111792`
- **Sub-500 nM CNS Ion-Channel Liability**: Without MD validation (`mv = None`), live ChEMBL confirms **`GABA-A receptor IC50 = 430.0 nM`** (`alpha1/beta2/gamma2` activity `1.11–1.91`; `CHEMBL321866` `100%`, `432604`/`107932` `76.5%`) in CNS-penetrant `ALogP = 4.53` / `PSA = 40.54 A^2` space.
- **Verdict (`DOWNGRADE_RISK`)**: Sedative/ataxia `GABA-A` CNS channel off-target.
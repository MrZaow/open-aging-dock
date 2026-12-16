<!-- task_key=red_team_audit:15pgdh_CHEMBL61304 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL61304`
- **Severe CNS Polypharmacology**: Live ChEMBL confirms potent binding across **`Sigma-1 receptor IC50 = 213.0 nM`**, **`5-HT1A IC50 = 414.0 nM`**, and **`5-HT2A IC50 = 590.0 nM`** with high brain-penetrant `ALogP = 4.05` / `PSA = 32.26 A^2`, outweighing its `0.928 A` MD pose (`QED 0.602`).
- **Verdict (`DOWNGRADE_RISK`)**: Sub-600 nM serotonin/sigma polypharmacology and CNS-penetrant lipophilicity.
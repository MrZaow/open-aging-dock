<!-- task_key=red_team_audit:15pgdh_CHEMBL106969 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL106969`
- **MD Failure & CNS/Vascular Polypharmacology**: Drifted to **`3.738 A` (`MARGINAL_BINDER`)**, very low `PSA = 23.47 A^2`, plus **`alpha1-adrenergic IC50 = 2,133 nM`**, **`NMDA IC50 = 5,000 nM`**, and tight therapeutic index `TI = 0.43` (`CHEMBL258032` `84.2%`).
- **Verdict (`DOWNGRADE_RISK`)**: Dual CNS/vascular off-targets, narrow `TI`, and `3.74 A` MD instability.
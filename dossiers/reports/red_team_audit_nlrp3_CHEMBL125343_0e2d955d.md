<!-- task_key=red_team_audit:nlrp3_CHEMBL125343 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL125343`
- **MD Instability & Lipophilicity**: Despite `OXTR > 10 uM` / `AVPR > 100 uM` selectivity, drifted to **`3.490 A` (`MARGINAL_EXPLICIT`)** in explicit-solvent MD AND violates `Ro5 = 1` (**`ALogP = 5.19`**, `CHEMBL341119` `70.0%`).
- **Verdict (`DOWNGRADE_RISK`)**: Exceeds `ALogP 5` and fails `<3.0 A` explicit-solvent retention.
<!-- task_key=red_team_audit:nlrp3_CHEMBL30827 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL30827`
- **MD & Transporter Liability**: Ultra-tight **`0.775 A` MD RMSD** (`QED 0.694`, `ALogP 2.98`, `TPSA 51.71 A^2`, `0` PAINS, `3` analogs `CHEMBL1619609`/`1402205` `83.6%`, `30882` `82.1%`), **however** modulates **`ABCB1 (P-gp)` (`Ratio 7.5`, `MCF7 21%` tox)** and embeds a basic `N-methylpiperazine` (`hERG` risk).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure cell-free `NLRP3` ATPase `IC50`, `hERG` patch-clamp, & `P-gp` transporter DDI.
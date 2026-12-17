<!-- task_key=red_team_audit:15pgdh_CHEMBL16016 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL16016`
- **Covalent Serine-Hydrolase Reactivity & Drift**: Exceeds `<3.0 A` MD (`MARGINAL_BINDER 3.049 A`) with low `PSA = 30.21 A^2`, while live ChEMBL records **`Chymotrypsin-C kinact = 0.047 min-1`** (`Ki = 63 uM`), confirming covalent acylation kinetics.
- **Verdict (`DOWNGRADE_RISK`)**: Covalent reactivity warning combined with unstable `>3.0 A` MD trajectory.
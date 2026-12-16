<!-- task_key=red_team_audit:15pgdh_CHEMBL122009 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL122009`
- **Metabolic Nuclear Receptor Activity**: Good developability (`ALogP 4.05`, `PSA 75.63 A^2`, `Ro5 = 0`, `0` alerts, `1.186 A` MD) paired with micromolar **`PPAR-alpha EC50 = 2,200 nM`** and **`PPAR-gamma EC50 = 3,000 nM`** (`CHEMBL118413` `87.8%`, `120574` `76.5%`, `120456` `70.9%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test human `15-PGDH IC50` (`<200 nM` target) & confirm absence of `PPARgamma`-driven adipogenesis/fluid retention.
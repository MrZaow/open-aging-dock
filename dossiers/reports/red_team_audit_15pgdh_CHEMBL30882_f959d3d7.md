<!-- task_key=red_team_audit:15pgdh_CHEMBL30882 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL30882`
- **Efflux & hERG Check**: Clean `Ro5 = 0` (`ALogP 4.22`, `PSA 48.47 A^2`, `MCF7 0%` tox, `CID 1883486`, `4` analogs `82.1–98.0%`), **but** displays **`P-gp (ABCB1) efflux ratio = 18.0`** (`MRP1 = 1.1`) plus a basic `N`-piperidinylacetamide.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Quantify recombinant `15-PGDH IC50`, `Caco-2` oral absorption (`P-gp 18x`), & `hERG`.
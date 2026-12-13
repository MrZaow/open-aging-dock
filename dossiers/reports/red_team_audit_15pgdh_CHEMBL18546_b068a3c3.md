<!-- task_key=red_team_audit:15pgdh_CHEMBL18546 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL18546` (`15pgdh_CHEMBL18546`)
- **Profile & Liability Check**: Tight `1.261 A` `STABLE_BINDER` (`0` other ChEMBL `>=70%` hits, `MW 264.28`, `QED 0.747`, `PC-3 IC50 = 100 uM`). **However**, ChEMBL documents **`HUVEC endothelial proliferation IC50 = 22,260 nM` (`22.3 uM`)** (`100 ug/embryo` zebrafish/embryo note), and the flat biaryl-pyridone-amide risks limited aqueous solubility.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run recombinant `15-PGDH` `IC50` (`<500 nM` required for `>40x` margin over `HUVEC`) plus kinetic solubility `pH 7.4`.
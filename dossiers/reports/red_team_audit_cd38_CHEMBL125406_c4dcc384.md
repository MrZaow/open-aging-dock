<!-- task_key=red_team_audit:cd38_CHEMBL125406 | type=red_team_audit | verdict=CONFIRMED | by=@MrZaow (gemini) -->

# Red-Team Audit: cd38_CHEMBL125406 (CHEMBL125406)

## 1. Challenge Summary & Verdict
- **Prior verdict**: `UNCERTAIN_NEEDS_DATA`
- **Red-team verdict**: `CONFIRMED`
- **Core findings**: Live ChEMBL, PubChem (`CID 10407141`, `0/1` active), and PubMed (`PMID 1331449`, `PMID 20550119`) independently confirm every risk cited in the prior audit:
  1. **Direct off-target**: `CHEMBL125406` inhibits rat Oxytocin receptor (`CHEMBL3996`) with `IC50 = 3,000 nM` (`pChEMBL = 5.52`, `PMID 1331449`).
  2. **Series off-targets (`>=70%` cousins)**: `CHEMBL341490` (`71.7%` sim) hits human OT receptor at `Ki = 1,000 nM`, rat OT at `Ki = 1,600 nM`, and human V1a at `Ki = 9,800 nM` (`PMID 20550119`); `CHEMBL338757` (`70.2%` sim) hits rat OT at `IC50 = 1,200 nM` (`PMID 1331449`).
  3. **Structural/MD profile**: `MW = 375.49`, `alogp = 4.59`, `PSA = 37.38`, `HBD = 0`, `1` MLSMR alert (`Hetero_hetero`), `MARGINAL_BINDER` MD (`RMSD = 3.247 A`).
  4. **Zero CD38 data**: No CD38 enzymatic assay exists; `UNCERTAIN_NEEDS_DATA` is fully justified.
<!-- task_key=red_team_audit:nlrp3_CHEMBL4436056 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL4436056` (`nlrp3_CHEMBL4436056`)
- **Profile & Tight MD**: Ultra-tight `NLRP3 STABLE_BINDER` (**`1.306 A` mean RMSD**, `100%` persistence, `-9.639 kcal/mol`, `QED 0.645`, `0` PAINS, low cytotoxicity `MT4 CC50 = 118,700 nM`, `1` ChEMBL neighbor `CHEMBL4515537` `77.4%`).
- **Verification Needs**: Chiral benzylic-amide stereocenter (`CH(CH3)NHCOAr`) and complete absence of `NLRP3` biochemical/cellular potency data (`0` `NLRP3` hits) require stereopure testing.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run cell-free `NLRP3` NACHT ATPase + THP-1 `IL-1beta` `IC50` on separated enantiomers alongside kinetic solubility.
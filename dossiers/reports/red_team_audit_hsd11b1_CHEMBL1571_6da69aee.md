<!-- task_key=red_team_audit:hsd11b1_CHEMBL1571 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `hsd11b1_CHEMBL1571` (`TESTOLACTONE`)
- **Structural & Pharmacological Evidence**: Exceeds `<3.0 A` OpenMM gate (`MARGINAL_BINDER`, `mean RMSD = 3.075 +/- 0.582 A`, `-10.907 kcal/mol`, `QED 0.6421`). ChEMBL (`CHEMBL1571`, `CAS 968-93-4`, `CID 13769`) confirms `Cytochrome P450 19A1` (`CHEMBL1978`, `Aromatase Ki = 35,000 nM`) inhibition with `hERG AC50 > 30,000 nM` (`oral=True`, `bbw=0`), but zero verified `HSD11B1` inhibition and endocrine estradiol-depletion liability.
- **Verdict (`DOWNGRADE_RISK`)**: Fails `<3.0 A` MD cutoff while suppressing systemic aromatase without human `HSD11B1` potency evidence.
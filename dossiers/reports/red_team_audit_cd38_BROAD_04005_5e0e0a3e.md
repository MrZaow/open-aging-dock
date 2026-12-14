<!-- task_key=red_team_audit:cd38_BROAD_04005 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `SHA-68` (`cd38_BROAD_04005`)
- **Stereochemistry & Off-Target Check**: `CHEMBL1765704` (`QED 0.657`) now passes OpenMM MD (**`STABLE_BINDER 1.832 A`** at `-10.826 kcal/mol`). While this single enantiomer attenuates `Neuropeptide S receptor` (`pKb = 6.0`, `CHEMBL1765703`/`469695` racemate hits `NPSR` at `5.3–25 nM`, `CHEMBL5075453` `90.4%`), diphenyl-piperazinone scaffolds carry enantiomer-purity sensitivity and low aqueous solubility.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test stereopure `SHA-68` in human `CD38` NADase `IC50` plus `NPSR1` and kinetic solubility `pH 7.4`.
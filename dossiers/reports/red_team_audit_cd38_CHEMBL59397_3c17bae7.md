<!-- task_key=red_team_audit:cd38_CHEMBL59397 | type=red_team_audit | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL59397` (`cd38_CHEMBL59397`)
- **Physicochemical & Safety Audit**: Exceptional Ro5 profile (`QED = 0.891`, `ALogP = 2.37`, `0` PAINS/Brenk/reactive alerts, non-basic N-acyl piperidine without labile aminals or basic hERG amines). Live ChEMBL returns **`0` potent direct activities** (`~11 uM` weak V1a background) and `4` tight series neighbors (`CHEMBL64520` `83.0%`, `CHEMBL59947` `82.2%`, `CHEMBL60054`/`59567` `80.9%`).
- **MD Validation**: OpenMM `STABLE_BINDER` (`RMSD 2.114 A`, `100%` persistence, `-10.579 kcal/mol` in the `CD38` NAD+ cleft).
- **Verdict (`CONFIRMED`)**: Cleanest `Catalog` `CD38` chemotype audited; advance to procurement/synthesis and human `CD38` NADase `IC50` assay.
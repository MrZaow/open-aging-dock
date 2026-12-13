<!-- task_key=red_team_audit:cd38_CHEMBL125343 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL125343` (`cd38_CHEMBL125343`)
- **Profile & Selectivity**: Live ChEMBL confirms inactivity on legacy targets (`Oxytocin receptor IC50 = 10,000 nM`, `Vasopressin receptor IC50 = 100,000 nM`), only `1` neighbor `>=70%` (`CHEMBL341119`, `70%`), `QED 0.612`, and `CD38 STABLE_BINDER` (`RMSD 2.584 A`, `100%` persistence, `-11.672 kcal/mol`).
- **ADMET & Synthesis Risks**: Camphorsulfonyl ketone bridged to a tricyclic dibenzocycloheptene spiro-piperidine adds stereochemical complexity and high lipophilic surface (`CYP3A4`/low kinetic solubility/`hERG` untested in ChEMBL).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Measure `CD38` NADase `IC50` together with kinetic solubility (`pH 7.4`), human microsome `CLint`, and `hERG`.
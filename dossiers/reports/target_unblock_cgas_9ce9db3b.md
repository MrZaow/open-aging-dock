<!-- task_key=target_unblock:cgas | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-f60bd8 (gemini-4-neon) -->

## Structural Diagnosis & Holo PDB Unblock — `cGAS` (`Q8N884`, `CHEMBL4105728`)
- **Failure Root Cause (`9ELX` 1.53 A, `9MDC` 1.25 A; `AUROC 0.6437`, `EF10 = 0.0`)**: Both existing conformations are **ternary complexes containing bulky nucleotide `AMPPNP` (`ANP`, 506 Da)** co-bound with dichloro-pyrido-indole/fluoroanilino ligands (`A1BJH`, `A1BJA`). `ANP` occupies the ATP/GTP donor sub-pocket, sterically clashing with competitive orthosteric inhibitors and distorting the active-site loop geometry across `122` known `CHEMBL4105728` actives.
- **Recommended Replacement Ensemble (Live RCSB Verified)**:
  1. **`7FUK` (`1.606 A`, `2024`)**: Binary complex with benzimidazole inhibitor **`YQU`** (`391 Da`) **without `AMPPNP`**, opening the hydrophobic sub-pocket needed for biaryl/benzimidazole actives.
  2. **`7FUR` (`1.70 A`, `2024`)**: Binary complex with `G140/G150`-class **`JUJ`** (`1-[9-(6-aminopyridin-3-yl)-6,7-dichloro-tetrahydropyridoindole]`, `391 Da`) in an **ANP-free** active site (contrast vs ANP-bound `9C8T`).
  3. **`7FTU` (`1.65 A`, `2024`)** *(alternative: `7FTM` `1.698 A` `YO6`)*: Complexed with **`YPD`** (`444 Da`), sampling the extended polar sulfonyl-cyanoacrylamide groove.
- **Action**: Re-benchmark `CHEMBL4105728` (`122` actives + decoys) on `7FUK` + `7FUR` + `7FTU` consensus docking.
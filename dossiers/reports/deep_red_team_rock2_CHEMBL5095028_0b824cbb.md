<!-- task_key=deep_red_team:rock2_CHEMBL5095028 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `GLPG-0259` (`rock2_CHEMBL5095028`)
- **Patent / Clinical Asset Status**: **Discontinued** **Galapagos NV** asset (`CAS 1195065-29-2`, `CID 44462738`, `0` ChEMBL `>=70%` analogs); Phase 2 RA development was **terminated in 2011** following an interim futility analysis (`ACR20/50/70` lack of efficacy), despite tolerable Phase 1/2 safety (`T1/2 ~26 h`).
- **Kinase Confounder & Missing Selectivity**: Holds `2.305 A` MD (`-10.339 kcal/mol`, `Ro5=0`, `ALogP 2.90`, `PSA 117.82 A^2`, `0` alerts), **but** `QED = 0.4529` and ChEMBL annotates a nanomolar ATP-competitive **`MAPKAPK5` (`MK5`/`PRAK`, `CHEMBL3094`) inhibitor** with zero `ROCK2` vs `MK5` selectivity or `hERG` (`CHEMBL240`) measurements.
- **Verdict (`DOWNGRADE_RISK`)**: Discontinued futility-terminated kinase asset lacking `ROCK2` potency/kinome margin over `MAPKAPK5`.
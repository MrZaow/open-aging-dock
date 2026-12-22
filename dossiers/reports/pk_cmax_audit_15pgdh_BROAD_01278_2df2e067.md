<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01278 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CW-008 -> 15-PGDH (`15pgdh_BROAD_01278`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status and PK Data Availability
- **Identity & Status**: Preclinical tool compound (`BROAD_01278`, PubChem `CID 59528098`, `KCIMKTNQCUDTFI-UHFFFAOYSA-N`, CAS `1134613-19-6`, `CHEMBL4303707`, `max_phase=None`, `oral=false`, `first_approval=None`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **PK Gaps**: Exhaustive queries across ChEMBL (`0` ADME/PK assays) and EuropePMC (`PMID:22886506`, `PMID:33784946`) yielded **zero human or quantitative animal PK parameters** (`Cmax`, oral `%F`, `fu`/protein binding, `t1/2`, clearance, and BBB/CSF exposure are all unpublished).

## 2. ChEMBL Properties, Pharmacology, and Target Coverage
- **ChEMBL (`CHEMBL4303707`)**: `MW 420.38`, `ALogP 3.81`, `PSA 97.20 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.46`, `6` total bioactivities (`0` with `pChEMBL`), `0` mechanisms, `0` drug warnings.
- **Experimental Activity vs. 15-PGDH**: Zero experimental `15-PGDH` (`HPGD`) potency data (`-10.603 kcal/mol` docking only, `md_verdict: null`). In ChEMBL, all `6` screening assays were inactive (`SARS-CoV-2` Caco-2 `8.27%` and Vero-E6 `-0.08%` at `10 µM`; `3CLpro 27.8%` at `20 µM`; `HDAC6 1.3–8.52%`).
- **Literature Profile**: Identified in `PMID:22886506` as a `cAMP/PKA/CREB` pathway activator stimulating osteoblast differentiation in human MSCs and bone formation in ovariectomized mice, and used as a PKA-activating positive control in placental gap-junction intercellular communication assays (`PMID:33784946`). No `hERG` or cytotoxicity flags were found in ChEMBL/EuropePMC, though systematic safety profiling is absent.

## 3. Conclusion
- Complete absence of human and preclinical PK (`Cmax`, `%F`, `fu`, `t1/2`), zero `15-PGDH` bioactivity, and uncharacterized systemic exposure enforce `PK_LOW_EXPOSURE`.
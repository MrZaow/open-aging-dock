<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314488 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tamuzimod -> ROCK2 (`rock2_CHEMBL5314488`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Trial Status, and PK Gaps
- **Clinical Dosing Regimen (`NCT05156125`, `NCT04451811`, `PMID:39793589`)**: Oral selective S1PR1 modulator (`VTX002` / `OPL-002`; **OpenFDA 404**). Evaluated in `NCT04451811` (`n=12`, single-dose PK at `5 mg` and `20 mg` tablet / `20 mg` SDD) and Phase 2 UC `NCT05156125` (`n=213` randomized to **`30 mg` or `60 mg PO QD`** for 13-week induction + LTE/OLE; OLE terminated for non-safety business reasons). Note: `NCT07287397` (`PIONEER-ALS`) tests an intracisternal gene therapy also named `VTx-002`, unrelated to small-molecule tamuzimod.
- **Human PK & BBB**: `PMID:39252206` characterizes S1PR modulators in UC as oral small molecules with a relatively short half-life and high volume of distribution, **but quantitative human `Cmax`, `%F`, `fu`, `t1/2`, and CSF/BBB measurements for tamuzimod were absent** from retrieved abstracts and `NCT05156125` results. High MW (`546.72`), high lipophilicity (`ALogP 5.69`, `2` Ro5 violations), `PSA 94.55 Å²`, and low `30–60 mg` GPCR-modulator dosing imply low free plasma exposure relative to µM ROCK2 thresholds.

## 2. ChEMBL Properties and Clinical Safety
- **ChEMBL (`CHEMBL5314488`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.35`. Zero ChEMBL bioactivity records (`total_acts = 0`), zero `ROCK2` data, and zero `hERG` data; docking `-10.551 kcal/mol`.
- **Clinical Safety (`NCT05156125`, `PMID:39793589`, `42965874`)**: Generally well tolerated in Phase 2 UC: **`0` deaths** across induction (`0/70` `60 mg`, `0/73` `30 mg`, `0/70` placebo) and OLE (`0/190`); induction SAEs **`3/70` (`4.3%`) at `60 mg`** and **`2/73` (`2.7%`) at `30 mg`** vs `0/70` placebo (`1` pulmonary oedema at `60 mg`, `4/37` LTE GGT elevations); OLE **lymphopenia occurred in `55/190` (`28.9%`)** (expected on-target S1PR1 lymphocyte sequestration). S1PR1 class risks include bradycardia, transaminase elevation, and rare macular edema (`PMID:42965874`, `39252206`).

## 3. Audit Conclusion
- Absence of verified human `Cmax`/`%F`/`fu` data, low `30–60 mg QD` GPCR dosing with `ALogP 5.69` / `2` Ro5 violations, and on-target `28.9%` lymphopenia capping dose escalation yield `PK_LOW_EXPOSURE`.
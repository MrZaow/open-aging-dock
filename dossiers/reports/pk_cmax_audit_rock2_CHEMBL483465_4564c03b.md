<!-- task_key=pk_cmax_audit:rock2_CHEMBL483465 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Elraglusib -> ROCK2 (`rock2_CHEMBL483465`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Route, Dosing Regimen, and PK/BBB Status
- **IV-Only Clinical Regimen (`PMID:37982822`, `40403387`, `41065505`, `NCT03678883`)**: Intravenous infusion (`60 min`–`4 h`), never oral (`OpenFDA 404`). Phase 1 (`n=67` monotherapy, `n=171` combo; `PMID:37982822`) escalated `1–15 mg/kg` IV twice weekly; initial RP2D of `15 mg/kg` BIW was **dose-reduced to `9.3 mg/kg` IV QW/BIW** due to vascular access catheter blockages and exacerbation of chemotherapy toxicities (`PMID:37982822`, `PMID:40403387`). `11` CTGov trials, including `2` sarcoma trials withdrawn for `IND withdrawn` (`NCT05116800`, `NCT04906876`).
- **Human PK & BBB**: Quantitative human `Cmax`, `%F`, `fu`, `t1/2`, and CSF levels were absent from retrieved abstracts. Although `MW 404.35`, `ALogP 3.36`, `PSA 82.70 Å²`, `HBD 1` (`0` Ro5 violations) appear CNS-compatible, `PMID:42797503` notes GSK-3β CNS ligands suffer P-gp efflux, and `PMID:42824466` flagged neurological/hematologic FAERS disproportionality and SH-SY5Y oxidative stress at `1 µM`.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL483465`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.52`. Selective **GSK-3β (`CHEMBL262`) inhibitor (`IC50 = 710 nM`, `pChEMBL = 6.15`)** with `600–5,000 nM` pancreatic cancer cell cytotoxicity (`4` records). Zero `ROCK2` bioactivity and zero `hERG` data; docking `-10.338 kcal/mol`.
- **Severe Clinical Toxicities (`PMID:37982822`, `40403387`, `41981308`, `NCT05010629`)**:
  - **Grade ≥3 TEAEs**: **`55.2%`** on monotherapy (`n=67`) and **`71.3%–85.7%`** with chemotherapy (`PMID:37982822`, `40403387`), including **`52.3%–52.4%` Grade ≥3 neutropenia**, `42.9%` leukopenia, `25.2%` anemia, and `16.8%–21.4%` fatigue (`PMID:41981308`, `40403387`).
  - **Visual & Vascular Toxicity**: **`83.3%` visual impairment** / transient visual changes (`PMID:40403387`, `37982822`) and central/peripheral **vascular catheter blockages** requiring dose reduction (`PMID:37982822`).

## 3. Audit Conclusion
- IV-only oncology dosing with `55.2%` monotherapy Grade ≥3 TEAEs, `83.3%` visual toxicity, catheter thrombosis/blockages, and myelosuppression requires `PK_SAFETY_BLOCK`.
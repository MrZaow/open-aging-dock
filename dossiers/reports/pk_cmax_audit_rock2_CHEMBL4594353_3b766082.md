<!-- task_key=pk_cmax_audit:rock2_CHEMBL4594353 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Unesbulin -> ROCK2 (`rock2_CHEMBL4594353`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, DDI, and BBB Profile
- **Clinical Dosing Regimen (`PMID:38684039`, `43058872`, `NCT03605550`, `NCT05269355`)**: Oral dispersible tablets (`PTC596`; `6` CTGov oncology trials; **OpenFDA 404**). Adult **RP2D = `300 mg` orally twice weekly (BIW)** with dacarbazine (`NCT05269355` Phase 2/3 `n=359` terminated for business decision) or paclitaxel/carboplatin (`NCT03206645`); pediatric DIPG/HGG RP2D = `200 mg/m²` BIW capped at `400 mg` (`NCT03605550`, `n=64`).
- **Human PK & DDI (`PMID:43058872`, `38129988`)**: Oral unesbulin reaches **`Tmax = 4 h`**, remains **detectable in plasma through `96 h`**, and exhibits dose-dependent `Cmax` and `AUC0-24h` increases (`PMID:43058872`; exact numeric `Cmax`, `%F`, and `fu` not printed in retrieved abstracts). Displays **dual clinical CYP1A2 DDI** (`PMID:38129988`, `n=29`): acute co-administration at `≥200 mg` inhibited CYP1A2-mediated dacarbazine metabolism (`-66.7%` AIC exposure), whereas repeated dosing **induced CYP1A2** (`+69.4%` AIC `Cmax`, `+57.9%` `AUCinf`).
- **BBB Penetration**: Investigated in pediatric DIPG/HGG (`NCT03605550`) and glioblastoma microdevice (`NCT04135807`), consistent with colchicine-binding-site BBB permeability (`MW 420.35`, `ALogP 4.75`, `PSA 81.65 Å²`, `0` Ro5 violations; `PMID:42744036`, `40806780`).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL4594353`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.47`. Zero ChEMBL bioactivity records (`0` `ROCK2`, `0` `hERG`); docking `-10.822 kcal/mol`. Acts as a cytotoxic **BMI-1 / colchicine-binding-site microtubule-destabilizing agent** (`PMID:42744036`, `43058872`).
- **Safety Blockers (`PMID:38684039`, `43058872`, `NCT05269355`)**: In Phase 1b LMS (`PMID:38684039`, `n=27`), **`75%` (`3/4`) at `400 mg` BIW**, `15.8%` (`3/19`) at `300 mg` BIW, and `25%` (`1/4`) at `200 mg` BIW experienced **DLTs**, predominantly **Grade 3/4 thrombocytopenia and neutropenia**. In ovarian cancer (`PMID:43058872`), Grade ≥3 TEAEs included **neutropenia (`40%`)** and **neutropenic fever (`12%`)**. In `NCT05269355` (`300 mg` BIW + DTIC), SAEs occurred in `81/238` (`34.0%`).

## 3. Audit Conclusion
- Cytotoxic microtubule/BMI-1 mechanism with steep BIW DLT myelosuppression (`75%` DLTs at `400 mg`), `40%` Grade ≥3 neutropenia, and complex CYP1A2 DDI enforces `PK_SAFETY_BLOCK`.
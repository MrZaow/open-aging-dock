<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297478 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vamotinib (PF-114) -> ROCK2 (`rock2_CHEMBL4297478`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Quantitative Exposure Gaps
- **Clinical Dosing Regimen**: Investigational oral ATP-competitive `BCR::ABL1` tyrosine kinase inhibitor (ponatinib structural analog sparing VEGFR-2; `OpenFDA` not found; `1` CT.gov trial `NCT02885766` in CML, `N=51`, `PMID:40298994` / `PMC12141164`). Dosed continuously at **`50–750 mg/day`**, with **MTD = `600 mg/day`** and **Phase 3 RP2D = `300 mg/day`**.
- **Human PK (`PMID:40298994` / `PMC12141164`, `MW = 532.57 g/mol`)**:
  - `Tmax ≈ 4 h`, **terminal `t1/2 = 13.5 h`**, steady-state reached after `8` days of QD dosing.
  - Less-than-dose-proportional increases in `AUC` and `Cmax` across `50–750 mg/day`; at doses `≥200 mg/day`, plasma concentrations exceeded `75 nM` (the `Ba/F3 BCR::ABL1 T315I` cytotoxic `IC50`), though `PMID:42934771` (`PMC13700276`) found high-level resistance persisted for `T315I` and P-loop mutants at clinically achievable plasma `Cave`.
  - **Missing PK Metrics**: Numerical human `Cmax` (`ng/mL`), `%F`, `fu`/protein binding, and CSF/BBB PK were not printed in retrieved abstracts/XML (`ALogP = 4.46`, `PSA = 65.77 Å²`, `HBD = 1`, `1` Ro5 violation, `QED = 0.39`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297478`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`.
- **Targets vs. ROCK2**: Potent cytotoxic **K562 (`CHEMBL385`) `BCR::ABL1` inhibitor (`IC50 = 1.0 nM`, `pChEMBL = 9.00`)** (`7` ChEMBL records). Zero experimental `ROCK2` or `hERG` bioactivity in ChEMBL (docking `-10.562 kcal/mol`).
- **Safety Blockers**: In `NCT02885766` (`PMID:40298994` / `PMC12141164`), **`600 mg/day` was the MTD due to Grade-3 psoriasis-like skin toxicity DLTs**, with **`7/51` (`13.7%`) Grade 3 toxic skin eruptions (`9/51` total)** across cohorts (though `0` vascular occlusive events were observed over median `6` months). Chronic oncology kinase blockade (`1.0 nM` ABL1) carries TKI class cardiopulmonary/transporter DDI risks (`PMID:37358999`, `PMID:43001929`).

## 3. Audit Conclusion
- Cytotoxic `1.0 nM` BCR-ABL1 kinase pharmacology, Grade 3 skin toxicity DLTs at `600 mg/day`, and unpublished `Cmax`/`%F`/`fu`/`BBB` dictate `PK_SAFETY_BLOCK`.
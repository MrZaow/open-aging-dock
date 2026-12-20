<!-- task_key=pk_cmax_audit:rock2_BROAD_01738 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Exatecan Mesylate -> ROCK2 (`rock2_BROAD_01738`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, IV Dosing, and Human Pharmacokinetics
- **Clinical Regimen & Halted Development**: Hexacyclic camptothecin derivative (`DX-8951f`, `CHEMBL3989759` mesylate / `CHEMBL1614650` parent, `OpenFDA 404`) administered **strictly intravenously** (`2.0 mg/m2` IV days 1,8 q3w in Phase 3 pancreatic cancer, PMID:16983112; `5.0–5.33 mg/m2` IV q3w, `2.1–2.75 mg/m2/wk` IV, or `0.3–0.5 mg/m2/day ×5` IV q3w in Phase 1/2, PMID:10963644, PMID:11595695, PMID:12796030, PMID:14586557). **Clinical standalone development was halted due to dose-limiting toxicities and short plasma half-life** (PMID:42799068), and it failed Phase 3 overall survival (PMID:16983112); it is now used exclusively as an **ADC payload** (e.g. deruxtecan/exatecan ADCs, PMID:27166974, PMID:40670773).
- **PK (%F, Cmax, fu) & Efflux**: **No oral formulation or oral `%F`** (`oral=false`). Linear IV PK with `CL = 1.65–2.1 L/h/m2` (total) / `6.8 L/h/m2` (lactone), `Vd = 20 L/m2` (`~40 L`), **`t1/2 = 7.15–9.5 h`** (`14 h` after 24h infusion, PMID:11230496; ChEMBL ADMET `6.7 h`), lactone:total AUC ratio `0.30` (PMID:11595695, PMID:11099328, PMID:14586557). Quantitative `Cmax` (`ng/mL`), `fu`, and human CSF concentrations were absent from retrieved abstracts; **`PSA 107.44 Å²`** and ChEMBL (`CHEMBL1614650`) / PMID:12237778 confirm **ABCG2 (BCRP) efflux**.

## 2. ChEMBL Properties, Potency, and Dose-Limiting Toxicities
- **ChEMBL (`CHEMBL3989759` / `CHEMBL1614650`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, parent `MW 435.46`, `ALogP 2.47`, `PSA 107.44`, `0` Ro5 violations, `QED 0.45`.
- **Targets vs. ROCK2**: Potent cytotoxic **DNA topoisomerase I (`CHEMBL1781`)** inhibitor; **zero** experimental `ROCK2` (`CHEMBL2973`) bioactivity in ChEMBL (`8` parent records; `0` ROCK2 hits); docking `-11.454 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Severe **dose-limiting myelosuppression**—Grade 3/4 **neutropenia (`30–50%`)**, **thrombocytopenia (`13–15%`)**, **anemia (`25%`)**, **neutropenic fever**, **stomatitis**, **hepatotoxicity**, and **acute pancreatitis** (PMID:16983112, PMID:10963644, PMID:11193901, PMID:14586557).

## 3. ClinicalTrials.gov & Audit Conclusion
- `42` trials (`NCT00004866`, `NCT00005938`, plus ADC trials `NCT06048718`, `NCT05865990`; `0` aging trials). IV-only cytotoxic chemotherapy halted for severe myelosuppression with ABCG2 efflux and zero `ROCK2` activity mandates `PK_SAFETY_BLOCK`.
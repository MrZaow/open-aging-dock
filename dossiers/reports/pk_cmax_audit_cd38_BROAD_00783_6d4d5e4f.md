<!-- task_key=pk_cmax_audit:cd38_BROAD_00783 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Brequinar -> CD38 (`cd38_BROAD_00783`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, PK, and BBB Profile
- **Development & Dosing**: Unapproved Phase 2/1 DHODH inhibitor (`DuP 785` / `NSC 368390`; OpenFDA not found). Dosed IV in legacy oncology Phase 1 studies (`15–2,250 mg/m²` q3w, `1,500–2,000 mg/m²` QW, `210–350 mg/m²/d x 5d` q28d; `PMID:2632251`, `PMID:2591433`, `PMID:8499153`, `PMID:2743343`) and orally at `200–500 mg/m²` QW/BIW in AML (`NCT03760666`) or `100 mg` PO QD x 5d in COVID-19 (`NCT04575038`, `NCT04425252`).
- **Human Plasma PK**: Biphasic/triphasic PK with terminal **`t1/2 = 8.1–10 h`** (`12.5–25.0 h` triphasic in `PMID:2632251`), non-linear AUC increase above `1,500 mg/m²` (`CLt = 6.9–22.1 mL/min`, `Vdss = 4.4–10.6 L/m²`), and `+47%` AUC / `+133%` `t1/2β` accumulation by Day 5 (`PMID:8499153`). In oral AML (`NCT03760666`), mean **`AUC = 130.5–546.5 µg·h/mL`**. Quantitative human `Cmax`, oral `%F`, `fu`, and CSF PK were absent from retrieved abstracts (`PMID:42283901` notes poor bioavailability/toxicity).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL38434`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 375.37`, `ALogP 5.85` (`1` Ro5 violation), `PSA 50.19 Å²`, `HBD 1`, `QED 0.49`.
- **Targets vs. CD38**: Sub-nanomolar **DHODH inhibitor (`IC50 = 0.48–10.0 nM`, `pChEMBL = 9.32`)** and **DHFR inhibitor (`IC50 = 1.8 nM`)**, depleting host pyrimidines and blocking mitochondrial ETC redox defense (`PMID:41549155`). Zero `CD38` bioactivity across `141` ChEMBL records (`STABLE_BINDER` docking `-10.63 kcal/mol`, `RMSD 1.392 Å`).
- **Safety Blockers**: AUC-correlated **dose-limiting thrombocytopenia (`<25,000/µL`, `P < 0.001`)**, **severe mucositis/stomatitis**, **severe desquamative dermatitis**, **neutropenia/leukopenia**, and **reversible transaminase elevation** (`PMID:8499153`, `PMID:2743343`, `PMID:2521297`). In `NCT03760666` (terminated for futility), SAEs included **febrile neutropenia, mucosal inflammation, stomatitis, bacteremia, lung infection, and death**. Repeated `0.3 µM` exposure impairs mitochondrial respiration in human renal RPTEC/TERT1 cells (`PMID:39900124`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `4` trials (`NCT03760666` terminated, `NCT05166876` terminated, `NCT04575038` & `NCT04425252` completed); `0` aging trials.
- **Conclusion**: Sub-nanomolar DHODH/DHFR cytotoxic antimetabolite causing thrombocytopenia, mucositis, desquamative dermatitis, and mitochondrial toxicity enforces `PK_SAFETY_BLOCK`.
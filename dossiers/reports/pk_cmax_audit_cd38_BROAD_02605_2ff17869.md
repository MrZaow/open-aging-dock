<!-- task_key=pk_cmax_audit:cd38_BROAD_02605 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
LY2584702 (`CHEMBL3545076`; MW `445.42 g/mol`, `max_phase = 1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is a terminated oral **p70S6K1 inhibitor** (`IC50 = 4.0 nM`, `Kd = 15.0 nM`; `hERG` `29%` inhibition; `OpenFDA 404`). Oral Phase 1 solid-tumor MTDs were **75 mg BID or 100 mg QD** (`NCT01394003`; `PMID:24440085`), with tablet/capsule bridging (`10–200 mg`) tested in `NCT01372085`. Human absolute `%F` is unpublished; food modestly raised `50 mg` `Cmax` (`668.9 -> 794.1 ng/mL`; `NCT01372085`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
ClinicalTrials.gov `NCT01372085` and `NCT01394003` post detailed human `Cmax`: in healthy volunteers (`NCT01372085`), fasted tablet `Cmax` was `198.2 ng/mL` (`10 mg`), `668.9 ng/mL` (`50 mg`), and `1,486.5 ng/mL` (`200 mg` = `3.34 uM`). In cancer patients at Day 8 (`NCT01394003`), **`100 mg QD` yielded `Cmax = 1,518.0 ng/mL` (`3.41 uM`)**, **`75 mg BID` yielded `1,347.1 ng/mL` (`3.02 uM`)**, and `100 mg BID` reached `2,529.3 ng/mL` (`5.68 uM`). PK was **non-dose-proportional and highly variable** (`%` `fu` unpublished). Crucially, **`NCT01394003` explicitly terminated** because *"The pharmacokinetic properties of the molecule do not allow for further dose escalation or development"* and *"The MTD was below the level required for efficacy"* (`PMID:24440085`). ChEMBL shows **zero CD38 activity** (`-10.762 kcal/mol` docking, `STABLE_BINDER`).

### BBB Penetration & Tissue Distribution
With `PSA = 75.52 A^2` (`ALogP = 4.30`, `HBD = 1`), `LY2584702` penetrates the rodent BBB (`30 mg/kg BID` PO inhibited GBM brain pS6K1; `PMID:39087397` / `PMC11342319`), though human CSF PK is unpublished.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **4 trials** (**0 aging trials**), **3 terminated** (`NCT01394003`, `NCT01115803`, `NCT01241461`). Phase 1 DLTs (`7/34`; `PMID:24440085`) included **Grade 3 vomiting, elevated lipase, pancreatitis, hypophosphatemia, fatigue, and nausea**, while `NCT01394003` recorded SAEs of **pulmonary embolism, decreased clotting factor V, ischaemic colitis, GI hemorrhage, and cardio-respiratory arrest** (`PMID:24456794` in combination), plus rat hepatic triglyceride accumulation via metabolite `4-APP` (`PMID:28465372`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Despite `3.0–3.4 uM` total `Cmax` and rodent BBB entry, **non-proportional PK terminating escalation below efficacy**, **Grade 3 pancreatitis/lipase, PE, ischaemic colitis, and cardio-respiratory arrest SAEs** across 3 terminated trials strictly block repurposing.
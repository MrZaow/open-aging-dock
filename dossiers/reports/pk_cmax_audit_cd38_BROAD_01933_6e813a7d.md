<!-- task_key=pk_cmax_audit:cd38_BROAD_01933 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Pictilisib (`CHEMBL521851`, `GDC-0941`; MW `513.65 g/mol`, `max_phase = 2.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an unapproved oral **pan-Class I PI3K inhibitor** (`PI3Kalpha Kd = 0.86 nM / IC50 = 3 nM`, `PI3Kdelta IC50 = 3 nM`, `hERG IC50 = 64,000 nM`; OpenFDA 404). Clinical RP2D is **330 mg orally once daily** (`PMID:25370471` / `PMC4287394`; `260–340 mg QD` in Phase 2 `NCT01437566`). Absolute human `%F` is unpublished, and as a weak base with pH-dependent solubility, co-administered **rabeprazole (PPI)** reduced fasted `Cmax` to **`0.31x`** and `AUC0-inf` to **`0.46x` (`42.9%` relative `F`)** (`PMID:24099279`; `PMID:28748626` / `PMC5702897`), while food increased `AUC` `1.28x`.

### Plasma Cmax & Unbound Fraction vs Target Exposure
In the Phase 1 escalation at **RP2D `330 mg QD`** (`n = 17`; `PMID:25370471` / `PMC4287394`), Day 1 `Cmax` was **`1.52 uM`** (`Tmax = 2 h`, `t1/2 = 15.7 h`), rising at Day 15 steady state to **`Cmax = 2.07 uM` (`1,063 ng/mL`)** (`AUC0-24 = 22.8 h*uM`, accumulation `1.2–2.2x`, `CL/F = 26.0 L/h`, `Vss = 191 L`). GDC-0941 binds **HSA Sudlow site I** (`Ka ~ 10^5 M^-1`; `PMID:36014303`), though quantitative human `%` `fu` is unpublished in retrieved sources. ChEMBL records **zero CD38 activity** (`-10.569 kcal/mol` docking, `STABLE_BINDER`).

### BBB Penetration & Tissue Distribution
High polar surface area (`PSA = 107.55 A^2`, `ALogP = 2.15`) and dual **P-gp + BCRP efflux** strongly restrict CNS access: mouse wild-type **brain-to-plasma ratio is only `0.02–0.06`** (increasing `30-fold` in `Mdr1a/b(-/-)/Bcrp1(-/-)` knockout mice without CNS pAkt inhibition in WT brain; `PMID:20522663`, `PMC4287394`).

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **17 oncology trials** (**0 aging trials**). **`NCT01918306` was terminated** because the *"company stopped production of study drug due to excessive toxicities, lack of efficacy"*, and `NCT00996892` terminated with no RP2D defined. Observed clinical toxicities include **DLT Grade 3 maculopapular rash (`450 mg` 2/3, `330 mg` 1/7), hyperglycemia/hyperinsulinemia, stomatitis, and pneumonitis** (`PMC4287394`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Despite achieving `2.07 uM` total steady-state `Cmax` at `330 mg QD`, **excessive pan-PI3K toxicities (DLT Grade 3 rash, hyperglycemia, pneumonitis), `NCT01918306` drug-production termination**, strong PPI pH-sensitivity, P-gp/BCRP brain exclusion, and zero CD38 bioactivity block repurposing.
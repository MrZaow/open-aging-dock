<!-- task_key=pk_cmax_audit:ephx2_BROAD_03706 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Regorafenib -> sEH / EPHX2 (`ephx2_BROAD_03706`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `160 mg` orally once daily with a low-fat meal for 21 days on / 7 days off per 28-day cycle (OpenFDA `Stivarga`; `PMID:23177515`, `PMID:22421192`; `80–120 mg` dose-reduced regimens in `PMID:32343640`, `PMID:41189363`, `PMID:42588736`).
- **Bioavailability (%F) & Clearance**: Mean relative tablet `%F = 69%–83%` vs oral solution (low-fat meal raises AUC `36%`; high-fat raises AUC `48%`; `Tmax = 4 h`; OpenFDA). Undergoes enterohepatic circulation via biliary `M-7` glucuronide excretion (`PMID:43153797`, OpenFDA). Elimination `t1/2 = 28 h` (parent), `25 h` (`M-2`), and `51 h` (`M-5`) via CYP3A4 and UGT1A9 (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**:
  - Single `160 mg` dose: geometric mean **`Cmax = 2.5 µg/mL` (`5.18 µM` at MW `482.82`)**, `AUC = 70.4 µg·h/mL`.
  - Steady-state (`160 mg QD`): geometric mean **`Cmax = 3.9 µg/mL` (`8.08 µM`)**, `AUC = 58.3 µg·h/mL` (`CV 35–44%`). Active `M-2` and `M-5` circulate at similar steady-state levels.
  - **Protein Binding**: **`99.5%`** bound to human plasma proteins (`fu = 0.005`; `M-2` `99.8%`, `M-5` `99.95%`; OpenFDA), yielding **unbound steady-state parent `Cmax ≈ 40.4 nM`**.
- **BBB Penetration**: Evaluated in glioblastoma (`NCT04051606`, `PMID:42325608` halted for futility at `160 mg` with `14` Grade 3/4 AEs in `13` patients; `80 mg` retrospective cohort `PMID:42588736`), consistent with efflux-restricted brain exposure (`ALogP 5.69`, `PSA 92.35 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1946170`)**: Phase `4`, `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `2012`, `MW 482.82`, `ALogP 5.69`, `PSA 92.35`, `1` Ro5 violation (`ALogP > 5`), `QED 0.41`.
- **Confirmed EPHX2 Potency vs. Kinase Off-Targets**: ChEMBL directly validates regorafenib as a picomolar human **EPHX2 (Bifunctional epoxide hydrolase 2) inhibitor (`IC50 = 0.5 nM`, `pChEMBL = 9.30`)**, matching its `STABLE_BINDER` pose (`-11.675 kcal/mol`, `RMSD 1.172 Å`). However, it simultaneously inhibits **BRAF, TIE2, VEGFR1–3, PDGFR-β, and RAF-1 at `IC50 = 1.5 nM` (`pChEMBL = 8.82`)** (OpenFDA/ChEMBL).
- **Safety Blockers**: Carries an **FDA Boxed Warning for severe and sometimes fatal hepatotoxicity** (OpenFDA), plus warnings for **severe hemorrhage**, **GI perforation/fistula**, **hypertension**, **cardiac ischemia/infarction**, **dermatologic toxicity (PPE)**, **PRES**, and pancreatic atrophy (`PMID:43090930`). Higher `Ctrough` (`≥2,848 ng/mL`) causes significantly more Cycle 1 SAEs (`30.0%` vs `4.3%`) and shorter PFS (`PMID:41189363`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `369` total trials (`21` in aging queries, e.g., `NCT05024539`, `NCT03305913`, `NCT04051606`), all oncology-focused.
- **Conclusion**: Although unbound `Cmax` (`~40.4 nM`) easily exceeds `EPHX2 IC50` (`0.5 nM`), the FDA Boxed Warning for fatal hepatotoxicity and equipotent `1.5 nM` pan-VEGFR/RAF toxicity impose a definitive `PK_SAFETY_BLOCK`.
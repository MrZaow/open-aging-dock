<!-- task_key=pk_cmax_audit:rock2_BROAD_04753 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Zanubrutinib -> ROCK2 (`rock2_BROAD_04753`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `160 mg` orally twice daily or `320 mg` once daily with or without food (OpenFDA, PMID:40900302, PMID:31340982).
- **Bioavailability (%F) & Clearance**: Low aqueous solubility (`0.0103 mg/mL`) and extensive CYP3A4 first-pass metabolism/P-gp efflux limit oral `%F` to **`~15%`** (PMID:40977435); `CL/F = 128 L/h`, `t1/2 = 2–4 h`, `Tmax = 2 h`, `87%` fecal excretion (OpenFDA). High-fat meal raises tablet `Cmax` `47–79%` with `<18%` AUC change (PMID:40900302).
- **Total & Unbound Plasma Cmax (OpenFDA)**:
  - `160 mg BID`: geometric mean steady-state **`Cmax = 295 ng/mL` (`625.6 nM` at MW `471.56`)**; `AUC24 = 2,099 ng·h/mL`.
  - `320 mg QD`: geometric mean steady-state **`Cmax = 537 ng/mL` (`1,138.8 nM`)**; `AUC24 = 1,917 ng·h/mL`.
  - Plasma protein binding is **`~94%`** (`fu ≈ 0.06`, OpenFDA), yielding **unbound `Cmax` of `37.5 nM` (`160 mg BID`) to `68.3 nM` (`320 mg QD`)**.
- **BBB / CSF Penetration**: Clinical CNS penetration evidenced by responses in PCNSL (`NCT05896007`, `ORR 89.7%` in ZRM), Bing-Neel syndrome (PMID:42937731, PMID:41341565), and CNS-CLL (PMID:42609778, PMID:42164119), with validated CSF assay sensitivity `1–200 ng/mL` (PMID:42453028), though `PSA 102.48 Å²` and P-gp efflux moderate brain partitioning.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3936761`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2019`, `MW 471.56`, `ALogP 4.22`, `PSA 102.48`, `0` Ro5 violations, `QED 0.52`.
- **Potency & Off-Targets vs. ROCK2**: Irreversible covalent **BTK** (`CHEMBL5251`) inhibitor (`IC50 = 0.3 nM`, `pChEMBL = 9.52`; `>95–100%` PBMC/lymph node BTK occupancy at `320 mg/day`, PMID:31340982, OpenFDA) with sub-3 nM off-target potency on `BMX` (`0.62 nM`), `BLK` (`1.13 nM`), `ERBB4` (`1.58 nM`), `TEC` (`2.0 nM`), `EGFR` (`2.4 nM`), and `TXK` (`2.95 nM`). Zero ROCK2 activity in ChEMBL (`269` records); docking `-10.477 kcal/mol`.
- **Safety Blockers**: Severe oncology toxicities preclude non-oncology aging repurposing—**grade ≥3 neutropenia (`18.6–44%`), thrombocytopenia (`15.4%`), pneumonia/opportunistic infections (`12.8–20.5%`), platelet-inhibition hemorrhage (collagen/CRP-XL), atrial fibrillation/flutter (`1.33–4.05%`)**, and FAERS cardiac/CNS toxicity signals (PMID:35303070, PMID:32393328, PMID:34253577, PMID:43034813, PMID:42930208, PMID:42952485, PMID:42812772, OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `243` total trials (`29` in aging/elderly B-cell malignancy searches, e.g., `NCT05428670`, `NCT06764017`); preclinical aged-mouse lung fibrosis study exists (PMID:41110481), but zero human aging trials.
- **Conclusion**: Irreversible B-cell immunosuppression, severe cytopenias/infections, bleeding, and arrhythmia risks at `37.5–68.3 nM` free exposure (plus zero ROCK2 potency) trigger `PK_SAFETY_BLOCK`.
<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03684 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: RAF265 -> NLRP3 (`nlrp3_BROAD_03684`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Oral PK, and BBB Profile
- **Development & Regimen**: Discontinued Phase 2 oral BRAF/VEGFR2 multikinase inhibitor (`CHIR-265`; OpenFDA not found). In the first-in-human melanoma trial (`NCT00304525`, `n=77`, `PMC5548886`), continuous oral **MTD was `48 mg` QD** (Phase 2 expansion cancelled Dec 2011; `NCT01352273` tested MEK162 combination).
- **Human Plasma PK (`PMC5548886`)**: Extensive distribution phase and very long terminal **`t1/2 ≈ 200 h` (`~8 days`)** with nearly dose-proportional `Cmax` and `AUC`; preclinical efficacious plasma `Ceff = 4,127 ng/mL` (`7.96 µM` at MW `518.42`) lay between `48 mg` and `67 mg` maintenance doses. Exact numeric human `Cmax`, `%F`, `fu`, and CSF PK were not printed in the retrieved text/tables (`NCT00304525` excluded patients with brain metastases).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL558752`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 518.42`, **`ALogP 6.93`** (`2` Ro5 violations), `PSA 80.65 Å²`, `HBD 2`, **`QED 0.25`**.
- **Kinase Polypharmacology vs. NLRP3**: Potent **BRAF/CRAF** and **VEGFR2** inhibitor plus nanomolar binding to **DDR1 (`Kd = 13.0 nM`)**, **GCN2 (`55.0 nM`)**, **STK10 (`60.0 nM`)**, **ZAK (`63.0 nM`)**, **RET (`72.0 nM`)**, and **KIT (`83.0 nM`)**. Zero `NLRP3` bioactivity across `175` ChEMBL records (`STABLE_BINDER` docking `-10.335 kcal/mol`, `RMSD 2.01 Å`).
- **Safety Blockers (`PMC5548886` Tables 2–3, `n=77`)**: **`53.2%` (`41/77`) experienced Grade 3/4 TEAEs** and `39%` required dose interruption/modification. DLTs and severe toxicities included **Grade 4 pulmonary embolism (`2` patients)**, **Grade 3 ataxia**, **Grade 2 toxic retinopathy** (`27.3%` vitreous floaters, `24.7%` photopsia), **Grade 3 lipase elevation (`8.7%` at MTD)**, **Grade 3/4 diarrhea (`9.8%`)**, **Grade 3/4 thrombocytopenia (`36.8%` at `67 mg`)**, **neutropenia**, **Grade 3/4 hypertension (`8.7–10.5%`)**, **unstable angina**, and **cutaneous squamous/basal cell carcinoma (`4.8%`)**.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `2` completed oncology trials (`NCT00304525`, `NCT01352273`), `0` aging trials.
- **Conclusion**: Severe multikinase/VEGFR2 toxicity (`53.2%` Grade 3/4 AEs, pulmonary emboli, retinopathy, ataxia, thrombocytopenia, secondary skin cancer), `~200 h` accumulation, and `2` Ro5 violations impose `PK_SAFETY_BLOCK`.
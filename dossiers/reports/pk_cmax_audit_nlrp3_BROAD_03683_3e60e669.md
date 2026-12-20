<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03683 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Radotinib -> NLRP3 (`nlrp3_BROAD_03683`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Brain Penetration
- **Clinical Dosing & Regulatory Status**: Second-generation BCR-ABL1 TKI approved only in South Korea (`Supect`); **not FDA-approved** (`OpenFDA 404`; ChEMBL `CHEMBL4297524` `max_phase=3.0`, `oral=false` unflagged). Clinical CML dosing is **`300 mg` or `400 mg` orally BID** (`RERISE` Phase 3 `NCT01511289`, PMID:28939746, PMID:32012231).
- **Human PK & Food Effect**: `Tmax ≈ 3 h`; fasted `t1/2 = 17.5 h` (`CL/F = 37.9 L/h`) in healthy subjects vs **`25.5–28.8 h` (`CL/F = 23.0 L/h`, `3.59×` Day 14 accumulation)** in CML patients (PMID:41894126, PMID:41304950). Food produces an extreme exposure surge: **`Cmax` increases `2.65-fold` and `AUC` `3.49-fold`** (`NCT06461078`, PMID:42624986, PMID:41894126). Exact numerical `%F`, `Cmax` (`ng/mL` assay range `5–3,000 ng/mL`, PMID:32095473), and `fu` values are absent from retrieved abstracts (noted as unpublished in PMID:39647393).
- **BBB Penetration**: Direct preclinical PK profiling (PMID:30919310) measured a **`5%` brain-to-plasma ratio** (`MW 530.51`, `ALogP 5.75`, `PSA 110.51 Å²`, `2` Ro5 violations).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4297524`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 530.51`, `ALogP 5.75`, `PSA 110.51`, `2` Ro5 violations, low `QED 0.29`.
- **Targets vs. NLRP3**: Potent **`Bcr/Abl` fusion kinase** inhibitor (`IC50 = 1.2 nM`, `pChEMBL = 8.92`). Zero experimental `NLRP3` bioactivity in ChEMBL (`1` record); docking `-10.375 kcal/mol` (`STABLE_BINDER`, `RMSD 2.749 Å`).
- **Safety Blockers**: Second-generation BCR-ABL1 TKI with oncology cytopenia, hyperbilirubinemia/hepatotoxicity, cutaneous, and `3.49×` food-effect overexposure risks (`PMID:28939746`, `PMID:32012231`), unapproved in US/EU.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `9` total (`7` CML including `NCT01511289`, `NCT03722420`, `1` food-effect `NCT06461078`, `1` Phase 2 Parkinson's `NCT04691661`; `0` aging trials).
- **Conclusion**: Unapproved `1.2 nM` BCR-ABL1 oncology TKI with `3.49×` food-effect variability, `5%` brain penetration, and zero `NLRP3` potency enforces `PK_SAFETY_BLOCK`.